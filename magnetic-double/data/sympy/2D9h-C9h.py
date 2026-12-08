# 2D9h-C9h (2D_9h(C_9h)): data/json/2D9h-C9h.json as a Python dict of SymPy values.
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
            '1E4p',
            '2E4p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            '1E3pp',
            '2E3pp',
            '1E4pp',
            '2E4pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E11hp',
            'E13hp',
            'E15hp',
            'E17hp',
            'E1hpp',
            'E3hpp',
            'E5hpp',
            'E7hpp',
            'E9hpp',
            'E11hpp',
            'E13hpp',
            'E15hpp',
            'E17hpp'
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/9/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/10/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/11/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/13/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/53/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/54/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/55/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/56/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/57/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/58/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/62/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/63/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/64/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/65/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/66/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/68/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/71/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/72/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/73/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/74/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/75/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/77/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/80/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/81/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/82/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/83/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/84/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/85/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/167/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/168/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/175/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/179/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/180/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/181/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/182/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/183/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/184/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/185/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/186/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/187/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/188/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/189/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/190/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/191/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/192/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/193/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/194/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/196/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/197/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/198/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/199/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/200/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/201/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/202/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/203/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/206/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/207/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/208/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/209/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/210/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/211/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/215/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/216/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/217/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/219/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/220/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/221/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/222/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/223/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/224/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/225/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/226/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/227/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/228/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/229/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/230/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/231/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/232/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/233/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/234/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/235/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/236/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/237/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/238/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/239/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/240/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/241/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/242/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/243/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/244/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/245/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/246/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/247/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/248/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/249/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/250/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/251/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/252/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/253/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/254/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/255/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/256/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/257/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/258/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/259/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/260/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/261/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/262/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/263/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/264/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/265/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/266/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/267/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/268/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/269/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/270/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/271/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/272/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/273/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/274/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/275/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/276/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/277/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/278/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/279/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/280/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/281/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/282/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/283/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/284/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/285/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/286/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/287/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/288/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/289/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/290/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/291/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/292/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/293/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/294/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/295/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/296/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/297/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/298/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/299/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/300/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/301/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/302/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/303/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/304/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/305/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/306/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/307/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/308/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/309/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/310/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/311/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/312/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/313/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/314/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/315/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/316/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/317/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/318/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/319/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/320/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/321/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/322/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/323/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/324/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/325/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/326/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/327/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/328/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/329/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/330/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/331/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/332/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/333/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/334/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/335/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/336/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/337/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/338/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/339/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/340/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/341/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/342/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/343/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/344/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/345/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/346/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/347/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/348/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/349/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/350/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/351/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/352/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/353/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/354/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/355/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/356/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/357/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/358/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/359/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/360/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/361/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/362/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/363/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/364/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/365/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/366/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/367/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/368/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/369/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/370/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/371/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/372/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/373/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/374/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/375/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/376/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/377/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/378/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/379/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/380/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/381/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/382/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/383/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/384/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/385/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/386/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/387/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/388/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/389/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/390/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/391/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/392/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/393/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/394/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/395/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/396/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/397/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/398/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/399/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/400/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/401/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/402/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/403/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/404/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/405/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/406/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/407/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/408/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/409/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/410/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/411/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/412/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/413/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/414/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/415/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/416/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/417/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/418/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/419/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/420/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/421/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/422/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/423/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/424/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/425/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/426/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/427/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/428/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/429/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/430/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/431/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/432/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/433/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/434/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/435/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/436/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/437/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/438/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/439/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/440/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/441/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/442/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/443/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/444/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/445/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/446/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/447/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/448/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/449/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/450/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/451/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/452/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/453/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/454/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/455/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/456/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/457/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/458/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/459/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/460/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/461/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/462/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/463/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/464/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/465/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/466/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/467/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/468/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/469/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/470/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/471/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/472/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/473/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/474/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/475/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/476/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/477/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/478/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/479/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/480/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/481/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/482/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/483/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/484/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/485/couplings/0',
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
                        'pointer': 'double/2C9h#/clebsch_gordan/products/486/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/487/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/488/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/489/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/490/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/491/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/492/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/493/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C9h#/clebsch_gordan/products/494/couplings/0',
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
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)))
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
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36)))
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
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,9)) + Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,9)) + Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,9)) + Rational(-1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,9)) + Rational(1,1)*exp(2*pi*I*Rational(5,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,9))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36)) + Rational(1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36)) + Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36)) + Rational(1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36)) + Rational(-1,1)*exp(2*pi*I*Rational(11,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,36))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,36))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,36)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C9'],
            ['bC9'],
            ['C92'],
            ['bC92'],
            ['C3'],
            ['bC3'],
            ['C94'],
            ['bC94'],
            ['C95'],
            ['bC95'],
            ['C32'],
            ['bC32'],
            ['C97'],
            ['bC97'],
            ['C98'],
            ['bC98'],
            ['sh'],
            ['bsh'],
            ['S9'],
            ['bS9'],
            ['S911'],
            ['bS911'],
            ['S3'],
            ['bS3'],
            ['S913'],
            ['bS913'],
            ['S95'],
            ['bS95'],
            ['S35'],
            ['bS35'],
            ['S97'],
            ['bS97'],
            ['S917'],
            ['bS917']
        ],
        'rows': [
            ['E1hp'],
            ['E3hp'],
            ['E5hp'],
            ['E7hp'],
            ['E9hp'],
            ['E11hp'],
            ['E13hp'],
            ['E15hp'],
            ['E17hp'],
            ['E1hpp'],
            ['E3hpp'],
            ['E5hpp'],
            ['E7hpp'],
            ['E9hpp'],
            ['E11hpp'],
            ['E13hpp'],
            ['E15hpp'],
            ['E17hpp']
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
            'irrep': 'E15hp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E17hp'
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
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E15hpp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E17hpp'
        }
    ],
    'frame': 'magnetic/D9h-C9h#/frame',
    'fusion': {
        'corepresentations': [
            'Ap',
            '1E1p',
            '2E1p',
            '1E2p',
            '2E2p',
            '1E3p',
            '2E3p',
            '1E4p',
            '2E4p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            '1E3pp',
            '2E3pp',
            '1E4pp',
            '2E4pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E11hp',
            'E13hp',
            'E15hp',
            'E17hp',
            'E1hpp',
            'E3hpp',
            'E5hpp',
            'E7hpp',
            'E9hpp',
            'E11hpp',
            'E13hpp',
            'E15hpp',
            'E17hpp'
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
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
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
                'a': 'Ap',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E17hpp',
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
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E17hpp',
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
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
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
                'a': '1E1pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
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
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E17hpp',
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
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E17hp',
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
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E17hpp',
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
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E17hp',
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
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E5hp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E7hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E17hp',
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
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E7hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E17hpp',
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
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E17hpp',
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
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E17hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D9h#',
        'H': 'double/2C9h#',
        'abstract_type': 'Dih(72)',
        'centralizer': {'normalizer_index': 36, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D9h-C9h#',
        'gap_smallgroup_id': [72, 6],
        'hermann_mauguin': "^d-18m'2'",
        'magnetic_type': 'III',
        'node': 'n15',
        'normalizer': {'index': 4, 'symbol': "2D_18h1'"},
        'symbol': '2D_9h(C_9h)',
        'symmetry_number': 'rotation/D9h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 36},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 36}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 72,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [36, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2C9h#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 16},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 20}
                    ],
                    'irrep': '1E1p',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 16},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 20}
                    ],
                    'irrep': '2E1p',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 32}
                    ],
                    'irrep': '1E2p',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/2'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 32}
                    ],
                    'irrep': '2E2p',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/3'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24}
                    ],
                    'irrep': '1E3p',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/4'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24}
                    ],
                    'irrep': '2E3p',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/5'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 28}
                    ],
                    'irrep': '1E4p',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/6'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 28}
                    ],
                    'irrep': '2E4p',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/7'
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
                            'degree': 18
                        }
                    ],
                    'irrep': 'App',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/8'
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
                            'degree': 34
                        }
                    ],
                    'irrep': '1E1pp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/9'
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
                            'degree': 34
                        }
                    ],
                    'irrep': '2E1pp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/10'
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
                            'degree': 22
                        }
                    ],
                    'irrep': '1E2pp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/11'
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
                            'degree': 22
                        }
                    ],
                    'irrep': '2E2pp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/12'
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
                            'degree': 30
                        }
                    ],
                    'irrep': '1E3pp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/13'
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
                            'degree': 30
                        }
                    ],
                    'irrep': '2E3pp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/14'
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
                            'degree': 26
                        }
                    ],
                    'irrep': '1E4pp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/15'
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
                            'degree': 26
                        }
                    ],
                    'irrep': '2E4pp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/16'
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
                            'degree': 35
                        }
                    ],
                    'irrep': 'E1hp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/17'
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
                            'degree': 33
                        }
                    ],
                    'irrep': 'E3hp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/18'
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
                            'degree': 31
                        }
                    ],
                    'irrep': 'E5hp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/19'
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
                            'degree': 29
                        }
                    ],
                    'irrep': 'E7hp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/20'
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
                            'degree': 27
                        }
                    ],
                    'irrep': 'E9hp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/21'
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
                            'degree': 25
                        }
                    ],
                    'irrep': 'E11hp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/22'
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
                            'degree': 23
                        }
                    ],
                    'irrep': 'E13hp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/23'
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
                            'degree': 21
                        }
                    ],
                    'irrep': 'E15hp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/24'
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
                            'degree': 19
                        }
                    ],
                    'irrep': 'E17hp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/25'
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
                            'degree': 35
                        }
                    ],
                    'irrep': 'E1hpp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/26'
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
                            'degree': 33
                        }
                    ],
                    'irrep': 'E3hpp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/27'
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
                            'degree': 31
                        }
                    ],
                    'irrep': 'E5hpp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/28'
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
                            'degree': 29
                        }
                    ],
                    'irrep': 'E7hpp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/29'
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
                            'degree': 27
                        }
                    ],
                    'irrep': 'E9hpp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/30'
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
                            'degree': 25
                        }
                    ],
                    'irrep': 'E11hpp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/31'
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
                            'degree': 23
                        }
                    ],
                    'irrep': 'E13hpp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/32'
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
                            'degree': 21
                        }
                    ],
                    'irrep': 'E15hpp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/33'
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
                            'degree': 19
                        }
                    ],
                    'irrep': 'E17hpp',
                    'module': 'double/2C9h#/invariants/binary/semi_invariants/34'
                }
            ]
        },
        'molien': {'irreps': 'double/2C9h#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D9h-C9h#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D9h-C9h#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D9h-C9h.json.gz',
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E15hp',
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E17hp',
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E15hpp',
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E17hpp',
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
                    'electric': {'denominator': [2, 9], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 9], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 2]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 3, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 3]}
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
                    'electric-toroidal': {'count': [0, 3, 0, 6, 0]},
                    'magnetic': {'count': [0, 7, 0, 10, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 5, 0, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 9], 'numerator': [4, 0, 5, 0, 1, 0, 0, 3, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 9], 'numerator': [0, 3, 0, 3, 0, 0, 1, 0, 5, 0, 4]},
                    'magnetic': {'denominator': [2, 9], 'numerator': [0, 7, 0, 3, 0, 0, 1, 0, 5]},
                    'magnetic-toroidal': {'denominator': [2, 9], 'numerator': [0, 0, 5, 0, 1, 0, 0, 3, 0, 7]}
                }
            }
        ]
    },
    'level_operators': [],
    'monomorphism': {
        'map': [0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 16, 17, 12, 13, 8, 9, 4, 5, 36, 37, 38, 39, 42, 43, 46, 47, 50, 51, 52, 53, 48, 49, 44, 45, 40, 41]
    },
    'representative': 18,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C9', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC9', 'elements': [3, 5], 'sign': 1},
        {'class': 'C92', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC92', 'elements': [7, 9], 'sign': 1},
        {'class': 'C3', 'elements': [10, 12], 'sign': 1},
        {'class': 'bC3', 'elements': [11, 13], 'sign': 1},
        {'class': 'C94', 'elements': [14, 16], 'sign': 1},
        {'class': 'bC94', 'elements': [15, 17], 'sign': 1},
        {
            'class': 'C2',
            'elements': [18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
            'sign': -1
        },
        {'class': 'sh', 'elements': [36, 37], 'sign': 1},
        {'class': 'S9', 'elements': [38, 40], 'sign': 1},
        {'class': 'bS9', 'elements': [39, 41], 'sign': 1},
        {'class': 'S97', 'elements': [42, 44], 'sign': 1},
        {'class': 'bS97', 'elements': [43, 45], 'sign': 1},
        {'class': 'S3', 'elements': [46, 48], 'sign': 1},
        {'class': 'bS3', 'elements': [47, 49], 'sign': 1},
        {'class': 'S95', 'elements': [50, 52], 'sign': 1},
        {'class': 'bS95', 'elements': [51, 53], 'sign': 1},
        {
            'class': 'sv',
            'elements': [54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71],
            'sign': -1
        }
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D9h#/spin_orbitals',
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
                                'corepresentation': 'E15hp',
                                'dim': 1,
                                'from': {'irrep': 'E15h', 'kappa': 1},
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
                                'corepresentation': 'E17hp',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': 'E15hpp',
                                'dim': 1,
                                'from': {'irrep': 'E15h', 'kappa': 1},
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
                                'corepresentation': 'E17hpp',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': 'E17hp',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': 'E17hpp',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': 'E15hp',
                                'dim': 1,
                                'from': {'irrep': 'E15h', 'kappa': 1},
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
                                'corepresentation': 'E17hp',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': 'E15hpp',
                                'dim': 1,
                                'from': {'irrep': 'E15h', 'kappa': 1},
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
                                'corepresentation': 'E17hpp',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': 'E11hp',
                                'dim': 1,
                                'from': {'irrep': 'E11h', 'kappa': 1},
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
                                'corepresentation': 'E13hp',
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
                                'corepresentation': 'E11hpp',
                                'dim': 1,
                                'from': {'irrep': 'E11h', 'kappa': 1},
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
                                'corepresentation': 'E13hpp',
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
                                'corepresentation': 'E17hp',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': 'E17hpp',
                                'dim': 1,
                                'from': {'irrep': 'E17h', 'kappa': 1},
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
                                'corepresentation': 'E13hp',
                                'dim': 1,
                                'from': {'irrep': 'E13h', 'kappa': 1},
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
                                'corepresentation': 'E15hp',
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
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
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
                                'corepresentation': 'E15hpp',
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
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E15hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E15hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E15h',
            'terms': [
                {'corepresentation': 'E15hp', 'multiplicity': 1},
                {'corepresentation': 'E15hpp', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E17hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E17hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E17h',
            'terms': [
                {'corepresentation': 'E17hp', 'multiplicity': 1},
                {'corepresentation': 'E17hpp', 'multiplicity': 1}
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
                    'corepresentation': 'E15hp',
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
                    'corepresentation': 'E15hpp',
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
                    'corepresentation': 'E15hp',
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
                    'corepresentation': 'E17hp',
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
                    'corepresentation': 'E15hpp',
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
                    'corepresentation': 'E17hpp',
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
                    'corepresentation': 'E15hp',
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
                    'corepresentation': 'E17hp',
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
                    'corepresentation': 'E17hp',
                    'dim': 1,
                    'from': {'irrep': 'E17h', 'kappa': 2},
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
                    'corepresentation': 'E15hpp',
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
                    'corepresentation': 'E17hpp',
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
                    'corepresentation': 'E17hpp',
                    'dim': 1,
                    'from': {'irrep': 'E17h', 'kappa': 2},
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
                    'corepresentation': 'E15hp',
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
                    'corepresentation': 'E15hp',
                    'dim': 1,
                    'from': {'irrep': 'E15h', 'kappa': 2},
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
                    'corepresentation': 'E17hp',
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
                    'corepresentation': 'E17hp',
                    'dim': 1,
                    'from': {'irrep': 'E17h', 'kappa': 2},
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
                    'corepresentation': 'E15hpp',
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
                    'corepresentation': 'E15hpp',
                    'dim': 1,
                    'from': {'irrep': 'E15h', 'kappa': 2},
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
                    'corepresentation': 'E17hpp',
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
                    'corepresentation': 'E17hpp',
                    'dim': 1,
                    'from': {'irrep': 'E17h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D9h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {
                'E11hp': 0,
                'E11hpp': 0,
                'E13hp': 0,
                'E13hpp': 0,
                'E15hp': 0,
                'E15hpp': 0,
                'E17hp': 0,
                'E17hpp': 0,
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
                'E15hp': 0,
                'E15hpp': 0,
                'E17hp': 0,
                'E17hpp': 0,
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
                'E15hp': 0,
                'E15hpp': 0,
                'E17hp': 0,
                'E17hpp': 0,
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
                'E15hp': 0,
                'E15hpp': 0,
                'E17hp': 0,
                'E17hpp': 0,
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
                'E15hp': 0,
                'E15hpp': 0,
                'E17hp': 0,
                'E17hpp': 0,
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
                'E15hp': 0,
                'E15hpp': 0,
                'E17hp': 0,
                'E17hpp': 0,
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
                'E15hp': 0,
                'E15hpp': 0,
                'E17hp': 0,
                'E17hpp': 0,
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
                'E13hp': 0,
                'E13hpp': 0,
                'E15hp': 0,
                'E15hpp': 0,
                'E17hp': 1,
                'E17hpp': 1,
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
                'E11hp': 0,
                'E11hpp': 0,
                'E13hp': 0,
                'E13hpp': 0,
                'E15hp': 1,
                'E15hpp': 1,
                'E17hp': 1,
                'E17hpp': 1,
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
                'E11hp': 0,
                'E11hpp': 0,
                'E13hp': 1,
                'E13hpp': 1,
                'E15hp': 1,
                'E15hpp': 1,
                'E17hp': 1,
                'E17hpp': 1,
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
                'E15hp': 1,
                'E15hpp': 1,
                'E17hp': 1,
                'E17hpp': 1,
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
                'E15hp': 1,
                'E15hpp': 1,
                'E17hp': 1,
                'E17hpp': 1,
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
                'E15hp': 1,
                'E15hpp': 1,
                'E17hp': 1,
                'E17hpp': 1,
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
                'E15hp': 1,
                'E15hpp': 1,
                'E17hp': 1,
                'E17hpp': 1,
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
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D9h-C9h#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n23',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n23',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n23',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n23',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n05',
                'class_size': 18,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n05',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n07',
                'class_size': 18,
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
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n23',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n05',
                'class_size': 9,
                'covers': ['n01', 'n02'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n11',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n23',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n07',
                'class_size': 9,
                'covers': ['n01', 'n03'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n11',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n01', 'n04'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n23',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n01',
                'class_size': 6,
                'covers': ['n02', 'n04'],
                'id': 'n09',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n13',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 6,
                'covers': ['n03', 'n04'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n15',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n01',
                'class_size': 9,
                'covers': ['n05', 'n06', 'n07'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n11',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n04'],
                'id': 'n12',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n23',
                'order': 9,
                'record': 'double/C9#',
                'symbol': 'C_9'
            },
            {
                'centralizer': 'n01',
                'class_size': 3,
                'covers': ['n05', 'n08', 'n09'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n19',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n06', 'n08'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n23',
                'order': 12,
                'record': 'double/2C3h#',
                'symbol': '2C_3h'
            },
            {
                'centralizer': 'n01',
                'class_size': 3,
                'covers': ['n07', 'n08', 'n10'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n19',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n08', 'n12'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n23',
                'order': 18,
                'record': 'double/2C9#',
                'symbol': '2C_9'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n09', 'n12'],
                'id': 'n17',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n20',
                'order': 18,
                'record': 'magnetic-double/D9-C9#',
                'symbol': 'D_9(C_9)'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n10', 'n12'],
                'id': 'n18',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n22',
                'order': 18,
                'record': 'magnetic-double/C9v-C9#',
                'symbol': 'C_9v(C_9)'
            },
            {
                'centralizer': 'n01',
                'class_size': 3,
                'covers': ['n11', 'n13', 'n14', 'n15'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n19',
                'order': 24,
                'record': 'magnetic-double/2D3h-C3h#',
                'symbol': '2D_3h(C_3h)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n13', 'n16', 'n17'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n23',
                'order': 36,
                'record': 'magnetic-double/2D9-C9#',
                'symbol': '2D_9(C_9)'
            },
            {
                'centralizer': 'n21',
                'class_size': 1,
                'covers': ['n14', 'n16'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n23',
                'order': 36,
                'record': 'double/2C9h#',
                'symbol': '2C_9h'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n15', 'n16', 'n18'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n23',
                'order': 36,
                'record': 'magnetic-double/2C9v-C9#',
                'symbol': '2C_9v(C_9)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n19', 'n20', 'n21', 'n22'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n23',
                'order': 72,
                'record': 'magnetic-double/2D9h-C9h#',
                'symbol': '2D_9h(C_9h)'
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
            'symmetrized_cube': [{'corepresentation': 'E15hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E7hp',
            'symmetrized_cube': [{'corepresentation': 'E15hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E9hp',
            'symmetrized_cube': [{'corepresentation': 'E9hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'App', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E11hp',
            'symmetrized_cube': [{'corepresentation': 'E3hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E13hp',
            'symmetrized_cube': [{'corepresentation': 'E3hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E15hp',
            'symmetrized_cube': [{'corepresentation': 'E9hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E17hp',
            'symmetrized_cube': [{'corepresentation': 'E15hpp', 'multiplicity': 1}],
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
            'symmetrized_cube': [{'corepresentation': 'E15hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E7hpp',
            'symmetrized_cube': [{'corepresentation': 'E15hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E9hpp',
            'symmetrized_cube': [{'corepresentation': 'E9hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'App', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E11hpp',
            'symmetrized_cube': [{'corepresentation': 'E3hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E13hpp',
            'symmetrized_cube': [{'corepresentation': 'E3hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E15hpp',
            'symmetrized_cube': [{'corepresentation': 'E9hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E17hpp',
            'symmetrized_cube': [{'corepresentation': 'E15hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C9h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D9h-C9h#/corepresentations',
    'vector_products': 'magnetic/D9h-C9h#/fusion',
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
            'level': 'E15hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
            'level': 'E17hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
            'level': 'E15hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
            'level': 'E17hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 18],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 18], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2]
                },
                'axial_odd': {
                    'denominator': [1, 2, 18],
                    'numerator': [2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 18],
                    'numerator': [4, 3, 5, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 5, 3, 4]
                },
                'axial_odd': {
                    'denominator': [1, 2, 18],
                    'numerator': [4, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3]
                },
                'polar_even': {'denominator': [2, 2, 9], 'numerator': [4, 0, 5, 0, 1, 0, 0, 3, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 9], 'numerator': [4, 0, 5, 0, 1, 0, 0, 3, 0, 3]}
            }
        }
    ]
}
