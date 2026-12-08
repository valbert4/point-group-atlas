# 2D10d-S20 (2D_10d(S_20)): data/json/2D10d-S20.json as a Python dict of SymPy values.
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
            '2E19h'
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/7/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/9/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/10/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/11/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/13/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/15/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/16/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/17/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/18/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/49/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/70/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/79/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/80/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/81/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/82/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/83/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/84/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/86/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/87/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/88/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/91/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/92/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/94/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/95/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/97/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/99/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/100/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/101/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/102/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/103/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/104/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/105/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/107/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/108/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/111/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/112/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/113/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/116/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/118/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/159/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/160/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/162/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/163/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/164/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/165/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/166/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/167/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/168/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/171/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/173/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/175/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/179/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/180/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/181/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/183/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/184/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/185/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/186/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/187/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/188/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/189/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/190/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/191/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/192/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/193/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/194/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/196/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/215/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/216/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/217/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/219/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/220/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/221/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/222/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/223/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/224/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/225/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/226/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/227/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/228/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/229/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/230/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/231/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/232/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/233/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/234/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/235/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/236/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/237/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/238/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/239/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/240/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/241/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/242/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/243/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/244/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/245/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/246/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/247/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/248/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/249/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/250/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/251/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/252/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/253/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/254/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/255/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/256/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/257/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/258/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E6',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/259/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/260/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/261/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/262/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/263/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/264/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/265/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/266/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/267/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/268/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/269/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/270/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/271/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/272/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/273/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/274/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/275/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/276/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/277/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E6',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/278/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/279/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/280/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/281/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/282/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/283/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/284/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/285/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/286/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/287/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/288/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/289/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/290/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/291/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/292/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/293/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/294/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/295/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/296/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/297/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/298/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/299/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/300/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/301/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/302/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/303/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/304/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/305/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/306/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/307/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/308/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/309/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/310/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/311/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/312/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/313/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/314/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/315/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/316/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/317/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/318/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/319/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/320/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/321/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/322/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/323/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/324/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/325/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/326/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/327/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/328/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/329/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/330/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/331/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/332/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/333/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/334/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/335/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/336/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/337/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/338/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E8',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/339/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/340/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/341/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/342/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/343/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/344/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/345/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/346/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/347/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/348/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/349/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/350/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/351/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/352/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/353/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/354/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/355/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/356/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/357/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E8',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/358/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/359/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/360/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/361/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/362/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/363/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/364/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/365/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/366/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/367/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/368/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/369/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/370/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/371/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/372/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/373/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/374/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/375/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/376/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/377/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/378/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/379/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/380/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/381/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/382/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/383/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/384/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/385/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '1E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/386/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/387/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/388/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '2E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/389/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/390/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/391/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/392/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/393/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/394/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/395/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/396/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/397/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/398/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/399/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/400/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/401/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/402/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/403/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/404/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/405/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/406/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/407/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/408/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/409/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/410/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/411/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/412/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/413/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/414/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/415/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/416/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/417/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/418/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/419/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/420/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/421/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/422/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/423/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/424/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/425/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/426/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/427/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/428/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/429/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/430/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/431/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/432/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/433/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/434/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/435/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/436/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/437/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/438/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/439/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/440/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/441/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/442/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/443/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/444/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/445/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/446/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/447/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/448/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/449/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/450/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/451/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/452/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/453/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/454/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/455/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/456/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/457/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/458/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/459/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/460/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/461/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/462/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/463/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/464/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/465/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/466/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/467/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/468/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/469/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/470/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/471/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/472/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/473/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/474/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/475/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/476/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/477/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/478/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/479/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/480/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/481/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/482/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/483/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/484/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/485/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/486/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/487/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/488/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/489/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/490/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/491/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/492/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/493/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/494/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/495/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/496/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/497/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/498/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/499/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/500/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/501/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/502/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/503/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/504/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/505/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/506/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/507/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/508/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/509/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/510/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/511/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/512/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/513/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/514/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/515/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/516/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/517/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/518/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E7h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/519/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/520/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/521/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/522/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/523/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/524/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/525/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/526/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/527/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/528/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/529/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/530/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/531/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E9h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/532/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/533/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/534/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/535/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/536/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/537/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/538/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/539/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/540/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/541/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/542/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/543/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E9h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/544/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E11h',
                'couplings': [
                    {
                        'c': 'B',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/545/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E11h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/546/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/547/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/548/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/549/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/550/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/551/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/552/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/553/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/554/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/555/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/556/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/557/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/558/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/559/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/560/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/561/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/562/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/563/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/564/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/565/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/566/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '2E8',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/567/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/568/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/569/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/570/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/571/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/572/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/573/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '1E13h',
                'couplings': [
                    {
                        'c': '2E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/574/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/575/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/576/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/577/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/578/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/579/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/580/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E13h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/581/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '2E13h',
                'couplings': [
                    {
                        'c': '1E3',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/582/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/583/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '2E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/584/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/585/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/586/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/587/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E13h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/588/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '1E15h',
                'couplings': [
                    {
                        'c': '2E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/589/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/590/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/591/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/592/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E15h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/593/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/594/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '2E15h',
                'couplings': [
                    {
                        'c': '1E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/595/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/596/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '2E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/597/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/598/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E15h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/599/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '1E17h',
                'couplings': [
                    {
                        'c': '2E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/600/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/601/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/602/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E17h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/603/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E17h',
                'b': '2E17h',
                'couplings': [
                    {
                        'c': '1E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/604/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E17h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/605/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E17h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/606/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E19h',
                'b': '1E19h',
                'couplings': [
                    {
                        'c': '2E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/607/couplings/0',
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
                        'pointer': 'double/2S20#/clebsch_gordan/products/608/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E19h',
                'b': '2E19h',
                'couplings': [
                    {
                        'c': '1E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S20#/clebsch_gordan/products/609/couplings/0',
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,40)) + Rational(1,1)*exp(2*pi*I*Rational(7,40)) + Rational(-1,1)*exp(2*pi*I*Rational(11,40)) + Rational(1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,40)) + Rational(-1,1)*exp(2*pi*I*Rational(7,40)) + Rational(1,1)*exp(2*pi*I*Rational(11,40)) + Rational(-1,1)*exp(2*pi*I*Rational(15,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,40)) + Rational(1,1)*exp(2*pi*I*Rational(5,40)) + Rational(-1,1)*exp(2*pi*I*Rational(9,40)) + Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,40)) + Rational(-1,1)*exp(2*pi*I*Rational(5,40)) + Rational(1,1)*exp(2*pi*I*Rational(9,40)) + Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,40))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,40))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,40)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C10'],
            ['bC10'],
            ['C5'],
            ['bC5'],
            ['C103'],
            ['bC103'],
            ['C52'],
            ['bC52'],
            ['C2'],
            ['bC2'],
            ['C53'],
            ['bC53'],
            ['C107'],
            ['bC107'],
            ['C54'],
            ['bC54'],
            ['C109'],
            ['bC109'],
            ['S20'],
            ['bS20'],
            ['S203'],
            ['bS203'],
            ['S4'],
            ['bS4'],
            ['S207'],
            ['bS207'],
            ['S209'],
            ['bS209'],
            ['S2011'],
            ['bS2011'],
            ['S2013'],
            ['bS2013'],
            ['S43'],
            ['bS43'],
            ['S2017'],
            ['bS2017'],
            ['S2019'],
            ['bS2019']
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
            ['2E19h']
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
        }
    ],
    'frame': 'magnetic/D10d-S20#/frame',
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
            '2E19h'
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
                'a': 'B',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': 'B',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E19h',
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
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E3',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E3',
                'b': '2E19h',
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
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E4',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E4',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E5',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E5',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E6',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E6',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E7',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E7',
                'b': '2E19h',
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
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E8',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E8',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E9h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E9',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E7h',
                'terms': [{'corepresentation': '1E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E7h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E7h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E9h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E11h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E13h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E15h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E19h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E17h', 'multiplicity': 1}]
            },
            {
                'a': '2E9',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E19h', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E19h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E19h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E17h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E17h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E3h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E15h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E15h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E7h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E11h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E13h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '1E7h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E7h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E9h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E13h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E7h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E9h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {'a': '1E9h', 'b': '2E9h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E9h',
                'b': '1E11h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E11h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E9h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E9h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E11h',
                'terms': [{'corepresentation': 'B', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E11h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '2E9h',
                'b': '2E19h',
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
                'terms': [{'corepresentation': '1E8', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E11h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E11h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '1E13h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E13h',
                'terms': [{'corepresentation': '2E8', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '2E11h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '1E13h',
                'terms': [{'corepresentation': '2E3', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '2E13h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E6', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '1E13h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '2E13h',
                'terms': [{'corepresentation': '1E3', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '1E15h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '2E15h',
                'terms': [{'corepresentation': '2E6', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E13h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '1E15h',
                'terms': [{'corepresentation': '2E5', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '2E15h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E4', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E15h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '2E15h',
                'terms': [{'corepresentation': '1E5', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '1E17h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '2E17h',
                'terms': [{'corepresentation': '2E4', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '2E15h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '1E17h',
                'terms': [{'corepresentation': '2E7', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '2E17h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '1E17h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '2E17h',
                'b': '2E17h',
                'terms': [{'corepresentation': '1E7', 'multiplicity': 1}]
            },
            {
                'a': '2E17h',
                'b': '1E19h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            },
            {
                'a': '2E17h',
                'b': '2E19h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E19h',
                'b': '1E19h',
                'terms': [{'corepresentation': '2E9', 'multiplicity': 1}]
            },
            {
                'a': '1E19h',
                'b': '2E19h',
                'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
            },
            {
                'a': '2E19h',
                'b': '2E19h',
                'terms': [{'corepresentation': '1E9', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D10d#',
        'H': 'double/2S20#',
        'abstract_type': 'Dih(80)',
        'centralizer': {'normalizer_index': 40, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D10d-S20#',
        'gap_smallgroup_id': [80, 7],
        'hermann_mauguin': "^d-202'm'",
        'magnetic_type': 'III',
        'node': 'n15',
        'normalizer': {'index': 4, 'symbol': "2D_20h1'"},
        'symbol': '2D_10d(S_20)',
        'symmetry_number': 'rotation/D10d#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 40},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 40}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 80,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [40, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2S20#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 20},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 20}
                    ],
                    'irrep': 'B',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/0'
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
                            'degree': 22
                        }
                    ],
                    'irrep': '1E1',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/1'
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
                            'degree': 22
                        }
                    ],
                    'irrep': '2E1',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/2'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 36}
                    ],
                    'irrep': '1E2',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/3'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 36}
                    ],
                    'irrep': '2E2',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/4'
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
                            'degree': 26
                        }
                    ],
                    'irrep': '1E3',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/5'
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
                            'degree': 26
                        }
                    ],
                    'irrep': '2E3',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/6'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 32}
                    ],
                    'irrep': '1E4',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/7'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 32}
                    ],
                    'irrep': '2E4',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/8'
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
                            'degree': 30
                        }
                    ],
                    'irrep': '1E5',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/9'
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
                            'degree': 30
                        }
                    ],
                    'irrep': '2E5',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/10'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 28}
                    ],
                    'irrep': '1E6',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/11'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 28}
                    ],
                    'irrep': '2E6',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/12'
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
                            'degree': 34
                        }
                    ],
                    'irrep': '1E7',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/13'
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
                            'degree': 34
                        }
                    ],
                    'irrep': '2E7',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/14'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 16},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24}
                    ],
                    'irrep': '1E8',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/15'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 16},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24}
                    ],
                    'irrep': '2E8',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/16'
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
                            'degree': 38
                        }
                    ],
                    'irrep': '1E9',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/17'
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
                            'degree': 38
                        }
                    ],
                    'irrep': '2E9',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/18'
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
                            'degree': 39
                        }
                    ],
                    'irrep': '1E1h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/19'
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
                            'degree': 39
                        }
                    ],
                    'irrep': '2E1h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/20'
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
                            'degree': 37
                        }
                    ],
                    'irrep': '1E3h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/21'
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
                            'degree': 37
                        }
                    ],
                    'irrep': '2E3h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/22'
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
                            'degree': 35
                        }
                    ],
                    'irrep': '1E5h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/23'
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
                            'degree': 35
                        }
                    ],
                    'irrep': '2E5h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/24'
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
                            'degree': 33
                        }
                    ],
                    'irrep': '1E7h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/25'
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
                            'degree': 33
                        }
                    ],
                    'irrep': '2E7h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/26'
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
                            'degree': 31
                        }
                    ],
                    'irrep': '1E9h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/27'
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
                            'degree': 31
                        }
                    ],
                    'irrep': '2E9h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/28'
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
                            'degree': 29
                        }
                    ],
                    'irrep': '1E11h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/29'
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
                            'degree': 29
                        }
                    ],
                    'irrep': '2E11h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/30'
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
                            'degree': 27
                        }
                    ],
                    'irrep': '1E13h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/31'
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
                            'degree': 27
                        }
                    ],
                    'irrep': '2E13h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/32'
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
                            'degree': 25
                        }
                    ],
                    'irrep': '1E15h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/33'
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
                            'degree': 25
                        }
                    ],
                    'irrep': '2E15h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/34'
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
                            'degree': 23
                        }
                    ],
                    'irrep': '1E17h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/35'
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
                            'degree': 23
                        }
                    ],
                    'irrep': '2E17h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/36'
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
                            'degree': 21
                        }
                    ],
                    'irrep': '1E19h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/37'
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
                            'degree': 21
                        }
                    ],
                    'irrep': '2E19h',
                    'module': 'double/2S20#/invariants/binary/semi_invariants/38'
                }
            ]
        },
        'molien': {'irreps': 'double/2S20#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D10d-S20#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D10d-S20#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D10d-S20.json.gz',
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'electric': {'denominator': [2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 20], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'A1', 'multiplicity': 2}, {'irrep': 'E9', 'multiplicity': 1}]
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
                        'denominator': [2, 20],
                        'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 2]
                    },
                    'magnetic': {
                        'denominator': [2, 20],
                        'numerator': [0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3]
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
                        {'irrep': 'E7', 'multiplicity': 1},
                        {'irrep': 'E9', 'multiplicity': 3}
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
                        'denominator': [2, 20],
                        'numerator': [4, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 3]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 3, 0, 3, 0, 0, 0, 0, 3, 0, 7, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 4]
                    },
                    'magnetic': {
                        'denominator': [2, 20],
                        'numerator': [0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 7, 0, 5, 0, 1, 0, 0, 1, 0, 5]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 20],
                        'numerator': [0, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 7]
                    }
                }
            }
        ]
    },
    'level_operators': [],
    'monomorphism': {
        'map': [0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 16, 17, 12, 13, 8, 9, 4, 5, 40, 41, 44, 45, 48, 49, 52, 53, 56, 57, 58, 59, 54, 55, 50, 51, 46, 47, 42, 43]
    },
    'representative': 20,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C10', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC10', 'elements': [3, 5], 'sign': 1},
        {'class': 'C5', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC5', 'elements': [7, 9], 'sign': 1},
        {'class': 'C103', 'elements': [10, 12], 'sign': 1},
        {'class': 'bC103', 'elements': [11, 13], 'sign': 1},
        {'class': 'C52', 'elements': [14, 16], 'sign': 1},
        {'class': 'bC52', 'elements': [15, 17], 'sign': 1},
        {'class': 'C2', 'elements': [18, 19], 'sign': 1},
        {
            'class': 'C2p',
            'elements': [20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39],
            'sign': -1
        },
        {'class': 'S20', 'elements': [40, 42], 'sign': 1},
        {'class': 'bS20', 'elements': [41, 43], 'sign': 1},
        {'class': 'S203', 'elements': [44, 46], 'sign': 1},
        {'class': 'bS203', 'elements': [45, 47], 'sign': 1},
        {'class': 'S4', 'elements': [48, 50], 'sign': 1},
        {'class': 'bS4', 'elements': [49, 51], 'sign': 1},
        {'class': 'S207', 'elements': [52, 54], 'sign': 1},
        {'class': 'bS207', 'elements': [53, 55], 'sign': 1},
        {'class': 'S209', 'elements': [56, 58], 'sign': 1},
        {'class': 'bS209', 'elements': [57, 59], 'sign': 1},
        {
            'class': 'sd',
            'elements': [60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79],
            'sign': -1
        }
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D10d#/spin_orbitals',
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
                                'corepresentation': '1E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': '2E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': '1E17h',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': '2E17h',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': '1E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': '2E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                        'orbital_id': 'E9'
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
                                'corepresentation': '1E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': '2E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': '1E17h',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': '2E17h',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': '1E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': '2E19h',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': '1E13h',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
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
                                'corepresentation': '2E13h',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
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
                                'corepresentation': '1E15h',
                                'dim': 1,
                                'from': {'irrep': 'E15h', 'kappa': 1},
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
                                'corepresentation': '2E15h',
                                'dim': 1,
                                'from': {'irrep': 'E15h', 'kappa': 1},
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
                                'corepresentation': '1E15h',
                                'dim': 1,
                                'from': {'irrep': 'E15h', 'kappa': 1},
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
                                'corepresentation': '2E15h',
                                'dim': 1,
                                'from': {'irrep': 'E15h', 'kappa': 1},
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
                                'corepresentation': '1E17h',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': '2E17h',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                        'orbital_id': 'E8'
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
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E11h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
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
                    'corepresentation': '1E19h',
                    'dim': 1,
                    'from': {'irrep': 'E19h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 21}],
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
                    'corepresentation': '2E19h',
                    'dim': 1,
                    'from': {'irrep': 'E19h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -21}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D10d#/subduction_basis',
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
                '1E19h': 1,
                '1E1h': 0,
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
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 0,
                '1E9h': 1,
                '2E11h': 1,
                '2E13h': 1,
                '2E15h': 1,
                '2E17h': 1,
                '2E19h': 1,
                '2E1h': 0,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 0,
                '2E9h': 1
            },
            {
                '1E11h': 1,
                '1E13h': 1,
                '1E15h': 1,
                '1E17h': 1,
                '1E19h': 1,
                '1E1h': 0,
                '1E3h': 0,
                '1E5h': 0,
                '1E7h': 1,
                '1E9h': 1,
                '2E11h': 1,
                '2E13h': 1,
                '2E15h': 1,
                '2E17h': 1,
                '2E19h': 1,
                '2E1h': 0,
                '2E3h': 0,
                '2E5h': 0,
                '2E7h': 1,
                '2E9h': 1
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D10d-S20#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n21',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n21',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n05',
                'class_size': 20,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n05',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 20,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n06',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n21',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n05',
                'class_size': 10,
                'covers': ['n01', 'n02'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n08',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 10,
                'covers': ['n01', 'n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n10',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n21',
                'order': 5,
                'record': 'double/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'n01',
                'class_size': 5,
                'covers': ['n04', 'n05'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n14',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': ['n04'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n21',
                'order': 8,
                'record': 'double/2S4#',
                'symbol': '2S_4'
            },
            {
                'centralizer': 'n01',
                'class_size': 5,
                'covers': ['n04', 'n06'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n14',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': ['n01', 'n07'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n21',
                'order': 10,
                'record': 'double/2C5#',
                'symbol': '2C_5'
            },
            {
                'centralizer': 'n01',
                'class_size': 4,
                'covers': ['n02', 'n07'],
                'id': 'n12',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n16',
                'order': 10,
                'record': 'magnetic-double/D5-C5#',
                'symbol': 'D_5(C_5)'
            },
            {
                'centralizer': 'n01',
                'class_size': 4,
                'covers': ['n03', 'n07'],
                'id': 'n13',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n17',
                'order': 10,
                'record': 'magnetic-double/C5v-C5#',
                'symbol': 'C_5v(C_5)'
            },
            {
                'centralizer': 'n01',
                'class_size': 5,
                'covers': ['n08', 'n09', 'n10'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n14',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': ['n04', 'n11'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n21',
                'order': 20,
                'record': 'double/2C10#',
                'symbol': '2C_10'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n05', 'n11', 'n12'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n18',
                'order': 20,
                'record': 'magnetic-double/2D5-C5#',
                'symbol': '2D_5(C_5)'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n06', 'n11', 'n13'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n20',
                'order': 20,
                'record': 'magnetic-double/2C5v-C5#',
                'symbol': '2C_5v(C_5)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n08', 'n15', 'n16'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n21',
                'order': 40,
                'record': 'magnetic-double/2D10-C10#',
                'symbol': '2D_10(C_10)'
            },
            {
                'centralizer': 'n19',
                'class_size': 1,
                'covers': ['n09', 'n15'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n21',
                'order': 40,
                'record': 'double/2S20#',
                'symbol': '2S_20'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n10', 'n15', 'n17'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n21',
                'order': 40,
                'record': 'magnetic-double/2C10v-C10#',
                'symbol': '2C_10v(C_10)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n14', 'n18', 'n19', 'n20'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': True,
                'normalizer': 'n21',
                'order': 80,
                'record': 'magnetic-double/2D10d-S20#',
                'symbol': '2D_10d(S_20)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1h',
            'symmetrized_cube': [{'corepresentation': '1E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E9', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1h',
            'symmetrized_cube': [{'corepresentation': '2E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E9', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E3h',
            'symmetrized_cube': [{'corepresentation': '1E9h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E7', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3h',
            'symmetrized_cube': [{'corepresentation': '2E9h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E7', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E5h',
            'symmetrized_cube': [{'corepresentation': '2E15h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E5', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E5h',
            'symmetrized_cube': [{'corepresentation': '1E15h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E5', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E7h',
            'symmetrized_cube': [{'corepresentation': '1E19h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E7h',
            'symmetrized_cube': [{'corepresentation': '2E19h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E9h',
            'symmetrized_cube': [{'corepresentation': '1E13h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E9h',
            'symmetrized_cube': [{'corepresentation': '2E13h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E11h',
            'symmetrized_cube': [{'corepresentation': '1E7h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E11h',
            'symmetrized_cube': [{'corepresentation': '2E7h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E13h',
            'symmetrized_cube': [{'corepresentation': '1E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E13h',
            'symmetrized_cube': [{'corepresentation': '2E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E15h',
            'symmetrized_cube': [{'corepresentation': '2E5h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E5', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E15h',
            'symmetrized_cube': [{'corepresentation': '1E5h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E5', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E17h',
            'symmetrized_cube': [{'corepresentation': '1E11h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E7', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E17h',
            'symmetrized_cube': [{'corepresentation': '2E11h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E7', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E19h',
            'symmetrized_cube': [{'corepresentation': '1E17h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E9', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E19h',
            'symmetrized_cube': [{'corepresentation': '2E17h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E9', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2S20#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D10d-S20#/corepresentations',
    'vector_products': 'magnetic/D10d-S20#/fusion',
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 20], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 20], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 20],
                    'numerator': [2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2]
                },
                'axial_odd': {
                    'denominator': [1, 2, 20],
                    'numerator': [2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'denominator': [2, 2, 20],
                    'numerator': [4, 3, 5, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 5, 3, 4]
                },
                'axial_odd': {
                    'denominator': [1, 2, 20],
                    'numerator': [4, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3]
                },
                'polar_even': {
                    'denominator': [2, 2, 20],
                    'numerator': [4, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 3]
                },
                'polar_odd': {
                    'denominator': [2, 2, 20],
                    'numerator': [4, 0, 5, 0, 1, 0, 0, 1, 0, 5, 0, 7, 0, 3, 0, 0, 0, 0, 3, 0, 3]
                }
            }
        }
    ]
}
