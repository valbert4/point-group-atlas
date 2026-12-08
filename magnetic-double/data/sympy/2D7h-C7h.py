# 2D7h-C7h (2D_7h(C_7h)): data/json/2D7h-C7h.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': True,
            'class': 'C2',
            'element_order': 2,
            'inverse_class': 'C2',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': [
            'Ap',
            '1E1p',
            '2E1p',
            '1E2p',
            '2E2p',
            '1E3p',
            '2E3p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            '1E3pp',
            '2E3pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E11hp',
            'E13hp',
            'E1hpp',
            'E3hpp',
            'E5hpp',
            'E7hpp',
            'E9hpp',
            'E11hpp',
            'E13hpp'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'Ap',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/167/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/168/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/175/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/179/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/180/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/181/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/183/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/184/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/185/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/186/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/187/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/188/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/189/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/190/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/191/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/192/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/193/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/194/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/196/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/215/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/216/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/217/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/219/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/220/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/221/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/222/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/223/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/224/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/225/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/226/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/227/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/228/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/229/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/230/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/231/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/232/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/233/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/234/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/235/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/236/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/237/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/238/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/239/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/240/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/241/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/242/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/243/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/244/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/245/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/246/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/247/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/248/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/249/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/250/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/251/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/252/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/253/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/254/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/255/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/256/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/257/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/258/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/259/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/260/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/261/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/262/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/263/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/264/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/265/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/266/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/267/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/268/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/269/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/270/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/271/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/272/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/273/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/274/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/275/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/276/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/277/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/278/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/279/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/280/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/281/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/282/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/283/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/284/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/285/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/286/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/287/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/288/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/289/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/290/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/291/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/292/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/293/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/294/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/295/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/296/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/297/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/298/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/299/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C7h#/clebsch_gordan/products/300/couplings/0',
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
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28)))
            ],
            [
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28)))
            ],
            [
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
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,28))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,28))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,28)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C7'],
            ['bC7'],
            ['C72'],
            ['bC72'],
            ['C73'],
            ['bC73'],
            ['C74'],
            ['bC74'],
            ['C75'],
            ['bC75'],
            ['C76'],
            ['bC76'],
            ['sh'],
            ['bsh'],
            ['S7'],
            ['bS7'],
            ['S79'],
            ['bS79'],
            ['S73'],
            ['bS73'],
            ['S711'],
            ['bS711'],
            ['S75'],
            ['bS75'],
            ['S713'],
            ['bS713']
        ],
        'rows': [
            ['E1hp'],
            ['E3hp'],
            ['E5hp'],
            ['E7hp'],
            ['E9hp'],
            ['E11hp'],
            ['E13hp'],
            ['E1hpp'],
            ['E3hpp'],
            ['E5hpp'],
            ['E7hpp'],
            ['E9hpp'],
            ['E11hpp'],
            ['E13hpp']
        ]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1hp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E3hp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E5hp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E7hp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E9hp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E11hp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E13hp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1hpp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E3hpp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E5hpp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E7hpp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E9hpp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E11hpp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E13hpp'
        }
    ],
    'frame': 'magnetic/D7h-C7h#/frame',
    'fusion': {
        'corepresentations': [
            'Ap',
            '1E1p',
            '2E1p',
            '1E2p',
            '2E2p',
            '1E3p',
            '2E3p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            '1E3pp',
            '2E3pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E11hp',
            'E13hp',
            'E1hpp',
            'E3hpp',
            'E5hpp',
            'E7hpp',
            'E9hpp',
            'E11hpp',
            'E13hpp'
        ],
        'products': [
            {
                'a': 'Ap',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E1hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E3hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E5hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E7hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E3hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E5hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E7hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E5hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E7hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D7h#',
        'H': 'double/2C7h#',
        'abstract_type': 'Dih(56)',
        'centralizer': {'normalizer_index': 28, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D7h-C7h#',
        'gap_smallgroup_id': [56, 5],
        'hermann_mauguin': "^d-14m'2'",
        'magnetic_type': 'III',
        'node': 'n09',
        'normalizer': {'index': 4, 'symbol': "2D_14h1'"},
        'symbol': '2D_7h(C_7h)',
        'symmetry_number': 'rotation/D7h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 28},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 28}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 56,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [28, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2C7h#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 16}
                    ],
                    'irrep': '1E1p',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 16}
                    ],
                    'irrep': '2E1p',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24}
                    ],
                    'irrep': '1E2p',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/2'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24}
                    ],
                    'irrep': '2E2p',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/3'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 20}
                    ],
                    'irrep': '1E3p',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/4'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 20}
                    ],
                    'irrep': '2E3p',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/5'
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
                            'degree': 14
                        }
                    ],
                    'irrep': 'App',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/6'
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
                            'degree': 26
                        }
                    ],
                    'irrep': '1E1pp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/7'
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
                            'degree': 26
                        }
                    ],
                    'irrep': '2E1pp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/8'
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
                            'degree': 18
                        }
                    ],
                    'irrep': '1E2pp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/9'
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
                            'degree': 18
                        }
                    ],
                    'irrep': '2E2pp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/10'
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
                            'degree': 22
                        }
                    ],
                    'irrep': '1E3pp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/11'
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
                            'degree': 22
                        }
                    ],
                    'irrep': '2E3pp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/12'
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
                            'degree': 27
                        }
                    ],
                    'irrep': 'E1hp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/13'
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
                            'degree': 25
                        }
                    ],
                    'irrep': 'E3hp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/14'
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
                            'degree': 23
                        }
                    ],
                    'irrep': 'E5hp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/15'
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
                            'degree': 21
                        }
                    ],
                    'irrep': 'E7hp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/16'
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
                            'degree': 19
                        }
                    ],
                    'irrep': 'E9hp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/17'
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
                            'degree': 17
                        }
                    ],
                    'irrep': 'E11hp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/18'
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
                            'degree': 15
                        }
                    ],
                    'irrep': 'E13hp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/19'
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
                            'degree': 27
                        }
                    ],
                    'irrep': 'E1hpp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/20'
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
                            'degree': 25
                        }
                    ],
                    'irrep': 'E3hpp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/21'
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
                            'degree': 23
                        }
                    ],
                    'irrep': 'E5hpp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/22'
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
                            'degree': 21
                        }
                    ],
                    'irrep': 'E7hpp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/23'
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
                            'degree': 19
                        }
                    ],
                    'irrep': 'E9hpp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/24'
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
                            'degree': 17
                        }
                    ],
                    'irrep': 'E11hpp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/25'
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
                            'degree': 15
                        }
                    ],
                    'irrep': 'E13hpp',
                    'module': 'double/2C7h#/invariants/binary/semi_invariants/26'
                }
            ]
        },
        'molien': {'irreps': 'double/2C7h#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D7h-C7h#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D7h-C7h#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D7h-C7h.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E1hp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E3hp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E5hp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E7hp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E9hp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E11hp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E13hp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E1hpp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E3hpp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E5hpp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E7hpp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E9hpp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E11hpp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E13hpp',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 7], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'A1p', 'multiplicity': 2}, {'irrep': 'E1pp', 'multiplicity': 1}]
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
                    'electric': {'denominator': [2, 7], 'numerator': [2, 0, 1, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 1, 0, 2]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 3, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 1, 0, 0, 0, 0, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 4},
                        {'irrep': 'E2p', 'multiplicity': 2},
                        {'irrep': 'E1pp', 'multiplicity': 3},
                        {'irrep': 'E3pp', 'multiplicity': 1}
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
                    'electric-toroidal': {'count': [0, 3, 0, 6, 1]},
                    'magnetic': {'count': [0, 7, 0, 10, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 5, 0, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 7], 'numerator': [4, 0, 5, 0, 1, 3, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 7], 'numerator': [0, 3, 0, 3, 1, 0, 5, 0, 4]},
                    'magnetic': {'denominator': [2, 7], 'numerator': [0, 7, 0, 3, 1, 0, 5]},
                    'magnetic-toroidal': {'denominator': [2, 7], 'numerator': [0, 0, 5, 0, 1, 3, 0, 7]}
                }
            }
        ]
    },
    'level_operators': [],
    'monomorphism': {
        'map': [0, 1, 2, 3, 6, 7, 10, 11, 12, 13, 8, 9, 4, 5, 28, 29, 30, 31, 34, 35, 38, 39, 40, 41, 36, 37, 32, 33]
    },
    'representative': 14,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C7', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC7', 'elements': [3, 5], 'sign': 1},
        {'class': 'C72', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC72', 'elements': [7, 9], 'sign': 1},
        {'class': 'C73', 'elements': [10, 12], 'sign': 1},
        {'class': 'bC73', 'elements': [11, 13], 'sign': 1},
        {
            'class': 'C2',
            'elements': [14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27],
            'sign': -1
        },
        {'class': 'sh', 'elements': [28, 29], 'sign': 1},
        {'class': 'S7', 'elements': [30, 32], 'sign': 1},
        {'class': 'bS7', 'elements': [31, 33], 'sign': 1},
        {'class': 'S75', 'elements': [34, 36], 'sign': 1},
        {'class': 'bS75', 'elements': [35, 37], 'sign': 1},
        {'class': 'S73', 'elements': [38, 40], 'sign': 1},
        {'class': 'bS73', 'elements': [39, 41], 'sign': 1},
        {
            'class': 'sv',
            'elements': [42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55],
            'sign': -1
        }
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D7h#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1hp',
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
                                'corepresentation': 'E1hpp',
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
                        'orbital_id': 'A1p'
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
                                'corepresentation': 'E11hp',
                                'dim': 1,
                                'from': {'irrep': 'E11h', 'kappa': 1},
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
                                'corepresentation': 'E13hp',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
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
                            },
                            {
                                'corepresentation': 'E11hpp',
                                'dim': 1,
                                'from': {'irrep': 'E11h', 'kappa': 1},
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
                                'corepresentation': 'E13hpp',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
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
                            }
                        ],
                        'orbital_id': 'E1p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E13hp',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E13hpp',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2pp'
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
                                'corepresentation': 'E1hp',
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
                                'corepresentation': 'E1hpp',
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
                        'orbital_id': 'A1p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E3hp',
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
                                'corepresentation': 'E5hp',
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
                                'corepresentation': 'E3hpp',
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
                                'corepresentation': 'E5hpp',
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
                        'orbital_id': 'E2p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1hp',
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
                                'corepresentation': 'E3hp',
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
                            },
                            {
                                'corepresentation': 'E1hpp',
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
                                'corepresentation': 'E3hpp',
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
                            }
                        ],
                        'orbital_id': 'E1pp'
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
                                'corepresentation': 'E11hp',
                                'dim': 1,
                                'from': {'irrep': 'E11h', 'kappa': 1},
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
                                'corepresentation': 'E13hp',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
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
                            },
                            {
                                'corepresentation': 'E11hpp',
                                'dim': 1,
                                'from': {'irrep': 'E11h', 'kappa': 1},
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
                                'corepresentation': 'E13hpp',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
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
                            }
                        ],
                        'orbital_id': 'E1p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E7hp',
                                'dim': 1,
                                'from': {'irrep': 'E7h', 'kappa': 1},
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
                                'corepresentation': 'E9hp',
                                'dim': 1,
                                'from': {'irrep': 'E9h', 'kappa': 1},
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
                            },
                            {
                                'corepresentation': 'E7hpp',
                                'dim': 1,
                                'from': {'irrep': 'E7h', 'kappa': 1},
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
                                'corepresentation': 'E9hpp',
                                'dim': 1,
                                'from': {'irrep': 'E9h', 'kappa': 1},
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
                            }
                        ],
                        'orbital_id': 'E3p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E13hp',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E13hpp',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_z3', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2pp'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E9hp',
                                'dim': 1,
                                'from': {'irrep': 'E9h', 'kappa': 1},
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
                                'corepresentation': 'E11hp',
                                'dim': 1,
                                'from': {'irrep': 'E11h', 'kappa': 1},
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
                                'corepresentation': 'E9hpp',
                                'dim': 1,
                                'from': {'irrep': 'E9h', 'kappa': 1},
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
                                'corepresentation': 'E11hpp',
                                'dim': 1,
                                'from': {'irrep': 'E11h', 'kappa': 1},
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
                        'orbital_id': 'E2pp'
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
                    'corepresentation': 'E1hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E1h',
            'terms': [
                {'corepresentation': 'E1hp', 'multiplicity': 1},
                {'corepresentation': 'E1hpp', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E3h',
            'terms': [
                {'corepresentation': 'E3hp', 'multiplicity': 1},
                {'corepresentation': 'E3hpp', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E5hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E5hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E5h',
            'terms': [
                {'corepresentation': 'E5hp', 'multiplicity': 1},
                {'corepresentation': 'E5hpp', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E7hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E7hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E7h',
            'terms': [
                {'corepresentation': 'E7hp', 'multiplicity': 1},
                {'corepresentation': 'E7hpp', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E9hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E9hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E9h',
            'terms': [
                {'corepresentation': 'E9hp', 'multiplicity': 1},
                {'corepresentation': 'E9hpp', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E11hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E11hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E11h',
            'terms': [
                {'corepresentation': 'E11hp', 'multiplicity': 1},
                {'corepresentation': 'E11hpp', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E13hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E13hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E13h',
            'terms': [
                {'corepresentation': 'E13hp', 'multiplicity': 1},
                {'corepresentation': 'E13hpp', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 132,
            'blocks': [
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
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
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E3hpp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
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
                    'corepresentation': 'E5hp',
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
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E3hpp',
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
                    'corepresentation': 'E5hpp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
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
                    'corepresentation': 'E5hp',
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
                    'corepresentation': 'E7hp',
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
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E3hpp',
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
                    'corepresentation': 'E5hpp',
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
                    'corepresentation': 'E7hpp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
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
                    'corepresentation': 'E5hp',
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
                    'corepresentation': 'E7hp',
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
                    'corepresentation': 'E9hp',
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
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E3hpp',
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
                    'corepresentation': 'E5hpp',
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
                    'corepresentation': 'E7hpp',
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
                    'corepresentation': 'E9hpp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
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
                    'corepresentation': 'E5hp',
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
                    'corepresentation': 'E7hp',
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
                    'corepresentation': 'E9hp',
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
                    'corepresentation': 'E11hp',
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
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E3hpp',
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
                    'corepresentation': 'E5hpp',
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
                    'corepresentation': 'E7hpp',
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
                    'corepresentation': 'E9hpp',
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
                    'corepresentation': 'E11hpp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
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
                    'corepresentation': 'E5hp',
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
                    'corepresentation': 'E7hp',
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
                    'corepresentation': 'E9hp',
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
                    'corepresentation': 'E11hp',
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
                    'corepresentation': 'E13hp',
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
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E3hpp',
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
                    'corepresentation': 'E5hpp',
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
                    'corepresentation': 'E7hpp',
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
                    'corepresentation': 'E9hpp',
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
                    'corepresentation': 'E11hpp',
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
                    'corepresentation': 'E13hpp',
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
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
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
                    'corepresentation': 'E5hp',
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
                    'corepresentation': 'E7hp',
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
                    'corepresentation': 'E9hp',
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
                    'corepresentation': 'E11hp',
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
                    'corepresentation': 'E13hp',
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
                    'corepresentation': 'E13hp',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E3hpp',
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
                    'corepresentation': 'E5hpp',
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
                    'corepresentation': 'E7hpp',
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
                    'corepresentation': 'E9hpp',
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
                    'corepresentation': 'E11hpp',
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
                    'corepresentation': 'E13hpp',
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
                    'corepresentation': 'E13hpp',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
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
                    'corepresentation': 'E5hp',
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
                    'corepresentation': 'E7hp',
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
                    'corepresentation': 'E9hp',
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
                    'corepresentation': 'E11hp',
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
                    'corepresentation': 'E11hp',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E13hp',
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
                    'corepresentation': 'E13hp',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E3hpp',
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
                    'corepresentation': 'E5hpp',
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
                    'corepresentation': 'E7hpp',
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
                    'corepresentation': 'E9hpp',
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
                    'corepresentation': 'E11hpp',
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
                    'corepresentation': 'E11hpp',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E13hpp',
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
                    'corepresentation': 'E13hpp',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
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
                    'corepresentation': 'E5hp',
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
                    'corepresentation': 'E7hp',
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
                    'corepresentation': 'E9hp',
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
                    'corepresentation': 'E9hp',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E11hp',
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
                    'corepresentation': 'E11hp',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E13hp',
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
                    'corepresentation': 'E13hp',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E3hpp',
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
                    'corepresentation': 'E5hpp',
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
                    'corepresentation': 'E7hpp',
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
                    'corepresentation': 'E9hpp',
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
                    'corepresentation': 'E9hpp',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E11hpp',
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
                    'corepresentation': 'E11hpp',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E13hpp',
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
                    'corepresentation': 'E13hpp',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hp',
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
                    'corepresentation': 'E3hp',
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
                    'corepresentation': 'E5hp',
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
                    'corepresentation': 'E7hp',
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
                    'corepresentation': 'E7hp',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 2},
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
                    'corepresentation': 'E9hp',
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
                    'corepresentation': 'E9hp',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E11hp',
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
                    'corepresentation': 'E11hp',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E13hp',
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
                    'corepresentation': 'E13hp',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1hpp',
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
                    'corepresentation': 'E3hpp',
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
                    'corepresentation': 'E5hpp',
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
                    'corepresentation': 'E7hpp',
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
                    'corepresentation': 'E7hpp',
                    'dim': 1,
                    'from': {'irrep': 'E7h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -21}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E9hpp',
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
                    'corepresentation': 'E9hpp',
                    'dim': 1,
                    'from': {'irrep': 'E9h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E11hpp',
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
                    'corepresentation': 'E11hpp',
                    'dim': 1,
                    'from': {'irrep': 'E11h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E13hpp',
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
                    'corepresentation': 'E13hpp',
                    'dim': 1,
                    'from': {'irrep': 'E13h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D7h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {
                'E11hp': 0,
                'E11hpp': 0,
                'E13hp': 0,
                'E13hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E3hp': 0,
                'E3hpp': 0,
                'E5hp': 0,
                'E5hpp': 0,
                'E7hp': 0,
                'E7hpp': 0,
                'E9hp': 0,
                'E9hpp': 0
            },
            {
                'E11hp': 0,
                'E11hpp': 0,
                'E13hp': 0,
                'E13hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E3hp': 1,
                'E3hpp': 1,
                'E5hp': 0,
                'E5hpp': 0,
                'E7hp': 0,
                'E7hpp': 0,
                'E9hp': 0,
                'E9hpp': 0
            },
            {
                'E11hp': 0,
                'E11hpp': 0,
                'E13hp': 0,
                'E13hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E3hp': 1,
                'E3hpp': 1,
                'E5hp': 1,
                'E5hpp': 1,
                'E7hp': 0,
                'E7hpp': 0,
                'E9hp': 0,
                'E9hpp': 0
            },
            {
                'E11hp': 0,
                'E11hpp': 0,
                'E13hp': 0,
                'E13hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E3hp': 1,
                'E3hpp': 1,
                'E5hp': 1,
                'E5hpp': 1,
                'E7hp': 1,
                'E7hpp': 1,
                'E9hp': 0,
                'E9hpp': 0
            },
            {
                'E11hp': 0,
                'E11hpp': 0,
                'E13hp': 0,
                'E13hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E3hp': 1,
                'E3hpp': 1,
                'E5hp': 1,
                'E5hpp': 1,
                'E7hp': 1,
                'E7hpp': 1,
                'E9hp': 1,
                'E9hpp': 1
            },
            {
                'E11hp': 1,
                'E11hpp': 1,
                'E13hp': 0,
                'E13hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E3hp': 1,
                'E3hpp': 1,
                'E5hp': 1,
                'E5hpp': 1,
                'E7hp': 1,
                'E7hpp': 1,
                'E9hp': 1,
                'E9hpp': 1
            },
            {
                'E11hp': 1,
                'E11hpp': 1,
                'E13hp': 1,
                'E13hpp': 1,
                'E1hp': 1,
                'E1hpp': 1,
                'E3hp': 1,
                'E3hpp': 1,
                'E5hp': 1,
                'E5hpp': 1,
                'E7hp': 1,
                'E7hpp': 1,
                'E9hp': 1,
                'E9hpp': 1
            }
        ],
        'twoJ_max': 13,
        'u': [
            {
                'E11hp': 0,
                'E11hpp': 0,
                'E13hp': 1,
                'E13hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E3hp': 0,
                'E3hpp': 0,
                'E5hp': 0,
                'E5hpp': 0,
                'E7hp': 0,
                'E7hpp': 0,
                'E9hp': 0,
                'E9hpp': 0
            },
            {
                'E11hp': 1,
                'E11hpp': 1,
                'E13hp': 1,
                'E13hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E3hp': 0,
                'E3hpp': 0,
                'E5hp': 0,
                'E5hpp': 0,
                'E7hp': 0,
                'E7hpp': 0,
                'E9hp': 0,
                'E9hpp': 0
            },
            {
                'E11hp': 1,
                'E11hpp': 1,
                'E13hp': 1,
                'E13hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E3hp': 0,
                'E3hpp': 0,
                'E5hp': 0,
                'E5hpp': 0,
                'E7hp': 0,
                'E7hpp': 0,
                'E9hp': 1,
                'E9hpp': 1
            },
            {
                'E11hp': 1,
                'E11hpp': 1,
                'E13hp': 1,
                'E13hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E3hp': 0,
                'E3hpp': 0,
                'E5hp': 0,
                'E5hpp': 0,
                'E7hp': 1,
                'E7hpp': 1,
                'E9hp': 1,
                'E9hpp': 1
            },
            {
                'E11hp': 1,
                'E11hpp': 1,
                'E13hp': 1,
                'E13hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E3hp': 0,
                'E3hpp': 0,
                'E5hp': 1,
                'E5hpp': 1,
                'E7hp': 1,
                'E7hpp': 1,
                'E9hp': 1,
                'E9hpp': 1
            },
            {
                'E11hp': 1,
                'E11hpp': 1,
                'E13hp': 1,
                'E13hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E3hp': 1,
                'E3hpp': 1,
                'E5hp': 1,
                'E5hpp': 1,
                'E7hp': 1,
                'E7hpp': 1,
                'E9hp': 1,
                'E9hpp': 1
            },
            {
                'E11hp': 1,
                'E11hpp': 1,
                'E13hp': 1,
                'E13hpp': 1,
                'E1hp': 1,
                'E1hpp': 1,
                'E3hp': 1,
                'E3hpp': 1,
                'E5hp': 1,
                'E5hpp': 1,
                'E7hp': 1,
                'E7hpp': 1,
                'E9hp': 1,
                'E9hpp': 1
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D7h-C7h#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n15',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n04',
                'class_size': 14,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 14,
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
                'centralizer': 'n04',
                'class_size': 7,
                'covers': ['n01', 'n02'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n08',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n06',
                'class_size': 7,
                'covers': ['n01', 'n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n08',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 7,
                'record': 'double/C7#',
                'symbol': 'C_7'
            },
            {
                'centralizer': 'n01',
                'class_size': 7,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n08',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01', 'n07'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 14,
                'record': 'double/2C7#',
                'symbol': '2C_7'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n02', 'n07'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n12',
                'order': 14,
                'record': 'magnetic-double/D7-C7#',
                'symbol': 'D_7(C_7)'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n03', 'n07'],
                'id': 'n11',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n14',
                'order': 14,
                'record': 'magnetic-double/C7v-C7#',
                'symbol': 'C_7v(C_7)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n04', 'n09', 'n10'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 28,
                'record': 'magnetic-double/2D7-C7#',
                'symbol': '2D_7(C_7)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n05', 'n09'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n15',
                'order': 28,
                'record': 'double/2C7h#',
                'symbol': '2C_7h'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n06', 'n09', 'n11'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 28,
                'record': 'magnetic-double/2C7v-C7#',
                'symbol': '2C_7v(C_7)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n08', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n15',
                'order': 56,
                'record': 'magnetic-double/2D7h-C7h#',
                'symbol': '2D_7h(C_7h)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E1hp',
            'symmetrized_cube': [{'corepresentation': 'E3hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E3hp',
            'symmetrized_cube': [{'corepresentation': 'E9hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E5hp',
            'symmetrized_cube': [{'corepresentation': 'E13hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E7hp',
            'symmetrized_cube': [{'corepresentation': 'E7hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'App', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E9hp',
            'symmetrized_cube': [{'corepresentation': 'E1hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E11hp',
            'symmetrized_cube': [{'corepresentation': 'E5hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E13hp',
            'symmetrized_cube': [{'corepresentation': 'E11hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E1hpp',
            'symmetrized_cube': [{'corepresentation': 'E3hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E3hpp',
            'symmetrized_cube': [{'corepresentation': 'E9hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E5hpp',
            'symmetrized_cube': [{'corepresentation': 'E13hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E7hpp',
            'symmetrized_cube': [{'corepresentation': 'E7hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'App', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E9hpp',
            'symmetrized_cube': [{'corepresentation': 'E1hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E11hpp',
            'symmetrized_cube': [{'corepresentation': 'E5hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E13hpp',
            'symmetrized_cube': [{'corepresentation': 'E11hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C7h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D7h-C7h#/corepresentations',
    'vector_products': 'magnetic/D7h-C7h#/fusion',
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
            'level': 'E1hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E3hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E5hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E7hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E9hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E11hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E13hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E1hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E3hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E5hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E7hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E9hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E11hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
            'level': 'E13hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 14], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [1]}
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
                    'denominator': [2, 2, 14],
                    'numerator': [2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2]
                },
                'axial_odd': {
                    'denominator': [1, 2, 14],
                    'numerator': [2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [2, 0, 1, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [2, 0, 1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 29, '1,3': 1, '2,1': 0, '2,2': 54, '3,1': 1},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 16, '1,2': 29, '1,3': 41, '2,1': 29, '2,2': 54, '3,1': 41},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 29, '2,2': 54, '3,1': 1},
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
                    'denominator': [2, 2, 14],
                    'numerator': [4, 3, 5, 3, 1, 0, 0, 0, 0, 0, 0, 1, 3, 5, 3, 4]
                },
                'axial_odd': {
                    'denominator': [1, 2, 14],
                    'numerator': [4, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3]
                },
                'polar_even': {'denominator': [2, 2, 7], 'numerator': [4, 0, 5, 0, 1, 3, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 7], 'numerator': [4, 0, 5, 0, 1, 3, 0, 3]}
            }
        }
    ]
}
