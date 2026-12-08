# 2D11h-C11h (2D_11h(C_11h)): data/json/2D11h-C11h.json as a Python dict of SymPy values.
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
            '1E5p',
            '2E5p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            '1E3pp',
            '2E3pp',
            '1E4pp',
            '2E4pp',
            '1E5pp',
            '2E5pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E11hp',
            'E13hp',
            'E15hp',
            'E17hp',
            'E19hp',
            'E21hp',
            'E1hpp',
            'E3hpp',
            'E5hpp',
            'E7hpp',
            'E9hpp',
            'E11hpp',
            'E13hpp',
            'E15hpp',
            'E17hpp',
            'E19hpp',
            'E21hpp'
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/7/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/10/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/11/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/13/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/15/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/16/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/17/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/18/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/65/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/66/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/67/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/68/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/69/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/70/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/71/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/72/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/76/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/77/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/78/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/79/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/80/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/81/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/82/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/84/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/87/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/88/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/89/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/90/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/91/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/92/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/93/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/95/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/98/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/99/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/100/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/101/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/102/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/103/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/104/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/105/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/153/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/154/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/155/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/156/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/157/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/158/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/160/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/164/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/165/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/166/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/167/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/168/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/170/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/172/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4p',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/175/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/176/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/177/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/178/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/179/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/180/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/181/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/183/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/184/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/185/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/186/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/187/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/188/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/189/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/190/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/191/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/192/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/193/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/194/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/196/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4p',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/215/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/216/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/217/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5p',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/219/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/220/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/221/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/222/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/223/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/224/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/225/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/226/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/227/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/228/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/229/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/230/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/231/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/232/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/233/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/234/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/235/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/236/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/237/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/238/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/239/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/240/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5p',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/241/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/242/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/243/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/244/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/245/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/246/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/247/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/248/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/249/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/250/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/251/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/252/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/253/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/254/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/255/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/256/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/257/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/258/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/259/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/260/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/261/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/262/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/263/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/264/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/265/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/266/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/267/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/268/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/269/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/270/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/271/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/272/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/273/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/274/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/275/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/276/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/277/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/278/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/279/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/280/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/281/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/282/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/283/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/284/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/285/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/286/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/287/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/288/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/289/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/290/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/291/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/292/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/293/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/294/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/295/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/296/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/297/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/298/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/299/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/300/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/301/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/302/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/303/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/304/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/305/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/306/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/307/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/308/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/309/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/310/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/311/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/312/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/313/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/314/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/315/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/316/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/317/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/318/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/319/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/320/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/321/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/322/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/323/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/324/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/325/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/326/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/327/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/328/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/329/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/330/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/331/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/332/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/333/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/334/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/335/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/336/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/337/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/338/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/339/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/340/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/341/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/342/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/343/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/344/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/345/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/346/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/347/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/348/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/349/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/350/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/351/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/352/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/353/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/354/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/355/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/356/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/357/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/358/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/359/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/360/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/361/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/362/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/363/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/364/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/365/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/366/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/367/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/368/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/369/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/370/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/371/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/372/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/373/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/374/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/375/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/376/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/377/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/378/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/379/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/380/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/381/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/382/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/383/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/384/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/385/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/386/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/387/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/388/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/389/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/390/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/391/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/392/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/393/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/394/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/395/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/396/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/397/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/398/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/399/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/400/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/401/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/402/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/403/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/404/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/405/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/406/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/407/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/408/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/409/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/410/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/411/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/412/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/413/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/414/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/415/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/416/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4pp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/417/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/418/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/419/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/420/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/421/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/422/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/423/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/424/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/425/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/426/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/427/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/428/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/429/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/430/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/431/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/432/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/433/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/434/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/435/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/436/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/437/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/438/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4pp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/439/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/440/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/441/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/442/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/443/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/444/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/445/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/446/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/447/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/448/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/449/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/450/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/451/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/452/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/453/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/454/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/455/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/456/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/457/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/458/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/459/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/460/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5pp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/461/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E1hp',
                'couplings': [
                    {
                        'c': 'E9hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/462/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E3hp',
                'couplings': [
                    {
                        'c': 'E13hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/463/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': 'E5hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/464/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': 'E17hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/465/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': 'E1hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/466/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'E21hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/467/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'E3hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/468/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'E19hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/469/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'E7hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/470/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'E15hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/471/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'E11hpp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/472/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': 'E11hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/473/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': 'E7hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/474/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': 'E15hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/475/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': 'E3hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/476/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': 'E19hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/477/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'E1hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/478/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'E21hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/479/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'E5hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/480/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'E17hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/481/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'E9hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/482/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5pp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'E13hp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/483/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/484/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/485/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/486/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/487/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/488/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/489/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/490/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/491/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/492/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/493/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/494/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/495/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/496/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/497/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/498/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/499/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/500/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/501/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/502/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/503/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/504/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/505/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/506/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/507/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/508/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/509/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/510/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/511/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/512/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/513/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/514/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/515/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/516/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/517/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/518/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/519/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/520/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/521/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/522/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/523/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/524/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/525/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/526/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E5hp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/527/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/528/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/529/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/530/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/531/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/532/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/533/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/534/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/535/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/536/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/537/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/538/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/539/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/540/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/541/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/542/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/543/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/544/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/545/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/546/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E7hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/547/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/548/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/549/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/550/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/551/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/552/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/553/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/554/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/555/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/556/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/557/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/558/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/559/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/560/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/561/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/562/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/563/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/564/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/565/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E9hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/566/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/567/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/568/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/569/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/570/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/571/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/572/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/573/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/574/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/575/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/576/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/577/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/578/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/579/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/580/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/581/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/582/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/583/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E11hp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/584/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/585/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/586/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/587/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/588/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/589/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/590/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/591/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/592/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/593/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/594/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/595/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/596/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/597/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/598/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/599/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/600/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E13hp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/601/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/602/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/603/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/604/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/605/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/606/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/607/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/608/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/609/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/610/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/611/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/612/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/613/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/614/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/615/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/616/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E15hp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/617/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/618/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/619/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/620/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/621/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/622/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/623/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/624/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/625/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/626/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/627/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/628/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/629/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/630/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/631/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E17hp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/632/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/633/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/634/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/635/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/636/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/637/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/638/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/639/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/640/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/641/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/642/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/643/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/644/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/645/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E19hp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/646/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/647/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/648/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/649/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/650/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/651/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/652/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/653/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/654/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/655/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/656/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/657/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/658/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E21hp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/659/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E1hpp',
                'couplings': [
                    {
                        'c': '2E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/660/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E3hpp',
                'couplings': [
                    {
                        'c': '1E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/661/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/662/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/663/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/664/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/665/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/666/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/667/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/668/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '2E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/669/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/670/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/671/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/672/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/673/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/674/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/675/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/676/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/677/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/678/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/679/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/680/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/681/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/682/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/683/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/684/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/685/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/686/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/687/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/688/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/689/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/690/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/691/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E5hpp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/692/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/693/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/694/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/695/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/696/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/697/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/698/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/699/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/700/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E7hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/701/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/702/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/703/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/704/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/705/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/706/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/707/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/708/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E9hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/709/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/710/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/711/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/712/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/713/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/714/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/715/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E11hpp',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/716/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/717/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/718/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/719/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/720/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/721/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hpp',
                'b': 'E13hpp',
                'couplings': [
                    {
                        'c': '2E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/722/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/723/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '2E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/724/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hpp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/725/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/726/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hpp',
                'b': 'E15hpp',
                'couplings': [
                    {
                        'c': '1E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/727/couplings/0',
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
                        'pointer': 'double/2C11h#/clebsch_gordan/products/728/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hpp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '2E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/729/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/730/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hpp',
                'b': 'E17hpp',
                'couplings': [
                    {
                        'c': '1E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/731/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hpp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/732/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '1E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/733/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hpp',
                'b': 'E19hpp',
                'couplings': [
                    {
                        'c': '2E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/734/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '2E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/735/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21hpp',
                'b': 'E21hpp',
                'couplings': [
                    {
                        'c': '1E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C11h#/clebsch_gordan/products/736/couplings/0',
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
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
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
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(4,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(2,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44)))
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
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)))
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
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(3,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44)))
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
                (Rational(1,1)*exp(2*pi*I*Rational(5,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)))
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
            ['bC1110'],
            ['sh'],
            ['bsh'],
            ['S11'],
            ['bS11'],
            ['S1113'],
            ['bS1113'],
            ['S113'],
            ['bS113'],
            ['S1115'],
            ['bS1115'],
            ['S115'],
            ['bS115'],
            ['S1117'],
            ['bS1117'],
            ['S117'],
            ['bS117'],
            ['S1119'],
            ['bS1119'],
            ['S119'],
            ['bS119'],
            ['S1121'],
            ['bS1121']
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
            ['E19hp'],
            ['E21hp'],
            ['E1hpp'],
            ['E3hpp'],
            ['E5hpp'],
            ['E7hpp'],
            ['E9hpp'],
            ['E11hpp'],
            ['E13hpp'],
            ['E15hpp'],
            ['E17hpp'],
            ['E19hpp'],
            ['E21hpp']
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
            'irrep': 'E19hp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E21hp'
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
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E19hpp'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'E21hpp'
        }
    ],
    'frame': 'magnetic/D11h-C11h#/frame',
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
            '1E5p',
            '2E5p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            '1E3pp',
            '2E3pp',
            '1E4pp',
            '2E4pp',
            '1E5pp',
            '2E5pp',
            'E1hp',
            'E3hp',
            'E5hp',
            'E7hp',
            'E9hp',
            'E11hp',
            'E13hp',
            'E15hp',
            'E17hp',
            'E19hp',
            'E21hp',
            'E1hpp',
            'E3hpp',
            'E5hpp',
            'E7hpp',
            'E9hpp',
            'E11hpp',
            'E13hpp',
            'E15hpp',
            'E17hpp',
            'E19hpp',
            'E21hpp'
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
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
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
                'a': 'Ap',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': 'Ap',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1p',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1p',
                'b': 'E21hpp',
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
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2p',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2p',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3p',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3p',
                'b': 'E21hpp',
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
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4p',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4p',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5p',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5p',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': 'App',
                'b': 'E21hpp',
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
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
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
                'a': '1E1pp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E1pp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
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
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E1pp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E2pp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E2pp',
                'b': 'E21hpp',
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
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '1E3pp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E3pp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E4pp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E4pp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '1E5pp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E1hp',
                'terms': [{'corepresentation': 'E9hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E3hp',
                'terms': [{'corepresentation': 'E13hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E5hp',
                'terms': [{'corepresentation': 'E5hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E7hp',
                'terms': [{'corepresentation': 'E17hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E9hp',
                'terms': [{'corepresentation': 'E1hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'E21hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'E3hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'E19hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'E7hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'E15hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E21hp',
                'terms': [{'corepresentation': 'E11hpp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': 'E11hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': 'E7hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': 'E15hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'E3hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'E19hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'E1hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'E21hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'E5hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'E17hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'E9hp', 'multiplicity': 1}]
            },
            {
                'a': '2E5pp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': 'E13hp', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E19hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E21hp',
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
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E1hp',
                'b': 'E21hpp',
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
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E19hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E21hp',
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
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E3hp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E5hp',
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E7hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E19hp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E21hp',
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
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E5hp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E7hp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E19hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E21hp',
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
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E7hp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E9hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E19hp',
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E21hp',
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
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E9hp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E11hp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E19hp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E21hp',
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E11hp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E13hp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E19hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E21hp',
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E13hp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E15hp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E19hp',
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E21hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E15hp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E17hp',
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E19hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E21hp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E17hp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E19hp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E21hp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
            },
            {
                'a': 'E19hp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E21hp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E1hpp',
                'terms': [{'corepresentation': '2E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E3hpp',
                'terms': [{'corepresentation': '1E1p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E3p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E4p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '2E2p', 'multiplicity': 1}]
            },
            {
                'a': 'E21hp',
                'b': 'E21hpp',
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
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1hpp',
                'b': 'E21hpp',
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
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E3hpp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E5hpp',
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5hpp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E7hpp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E7hpp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E9hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E9hpp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E11hpp',
                'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E11hpp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E13hpp',
                'terms': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E13hpp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hpp',
                'b': 'E15hpp',
                'terms': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hpp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E15hpp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E17hpp',
                'b': 'E17hpp',
                'terms': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E17hpp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E17hpp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E19hpp',
                'b': 'E19hpp',
                'terms': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E19hpp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '2E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E21hpp',
                'b': 'E21hpp',
                'terms': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D11h#',
        'H': 'double/2C11h#',
        'abstract_type': 'Dih(88)',
        'centralizer': {'normalizer_index': 44, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D11h-C11h#',
        'gap_smallgroup_id': [88, 5],
        'hermann_mauguin': "^d-22m'2'",
        'magnetic_type': 'III',
        'node': 'n09',
        'normalizer': {'index': 4, 'symbol': "2D_22h1'"},
        'symbol': '2D_11h(C_11h)',
        'symmetry_number': 'rotation/D11h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 44},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 44}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 88,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [44, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2C11h#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 20},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24}
                    ],
                    'irrep': '1E1p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 20},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24}
                    ],
                    'irrep': '2E1p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 40}
                    ],
                    'irrep': '1E2p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/2'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 40}
                    ],
                    'irrep': '2E2p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/3'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 16},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 28}
                    ],
                    'irrep': '1E3p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/4'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 16},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 28}
                    ],
                    'irrep': '2E3p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/5'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 36}
                    ],
                    'irrep': '1E4p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/6'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 36}
                    ],
                    'irrep': '2E4p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/7'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 32}
                    ],
                    'irrep': '1E5p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/8'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 32}
                    ],
                    'irrep': '2E5p',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/9'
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
                            'degree': 22
                        }
                    ],
                    'irrep': 'App',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/10'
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
                            'degree': 42
                        }
                    ],
                    'irrep': '1E1pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/11'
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
                            'degree': 42
                        }
                    ],
                    'irrep': '2E1pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/12'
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
                            'degree': 26
                        }
                    ],
                    'irrep': '1E2pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/13'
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
                            'degree': 26
                        }
                    ],
                    'irrep': '2E2pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/14'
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
                            'degree': 38
                        }
                    ],
                    'irrep': '1E3pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/15'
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
                            'degree': 38
                        }
                    ],
                    'irrep': '2E3pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/16'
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
                            'degree': 30
                        }
                    ],
                    'irrep': '1E4pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/17'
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
                            'degree': 30
                        }
                    ],
                    'irrep': '2E4pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/18'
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
                            'degree': 34
                        }
                    ],
                    'irrep': '1E5pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/19'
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
                            'degree': 34
                        }
                    ],
                    'irrep': '2E5pp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/20'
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
                            'degree': 43
                        }
                    ],
                    'irrep': 'E1hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/21'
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
                            'degree': 41
                        }
                    ],
                    'irrep': 'E3hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/22'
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
                            'degree': 39
                        }
                    ],
                    'irrep': 'E5hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/23'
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
                            'degree': 37
                        }
                    ],
                    'irrep': 'E7hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/24'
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
                            'degree': 35
                        }
                    ],
                    'irrep': 'E9hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/25'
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
                            'degree': 33
                        }
                    ],
                    'irrep': 'E11hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/26'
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
                            'degree': 31
                        }
                    ],
                    'irrep': 'E13hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/27'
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
                            'degree': 29
                        }
                    ],
                    'irrep': 'E15hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/28'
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
                            'degree': 27
                        }
                    ],
                    'irrep': 'E17hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/29'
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
                            'degree': 25
                        }
                    ],
                    'irrep': 'E19hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/30'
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
                            'degree': 23
                        }
                    ],
                    'irrep': 'E21hp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/31'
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
                            'degree': 43
                        }
                    ],
                    'irrep': 'E1hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/32'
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
                            'degree': 41
                        }
                    ],
                    'irrep': 'E3hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/33'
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
                            'degree': 39
                        }
                    ],
                    'irrep': 'E5hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/34'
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
                            'degree': 37
                        }
                    ],
                    'irrep': 'E7hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/35'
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
                            'degree': 35
                        }
                    ],
                    'irrep': 'E9hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/36'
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
                            'degree': 33
                        }
                    ],
                    'irrep': 'E11hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/37'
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
                            'degree': 31
                        }
                    ],
                    'irrep': 'E13hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/38'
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
                            'degree': 29
                        }
                    ],
                    'irrep': 'E15hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/39'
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
                            'degree': 27
                        }
                    ],
                    'irrep': 'E17hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/40'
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
                            'degree': 25
                        }
                    ],
                    'irrep': 'E19hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/41'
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
                            'degree': 23
                        }
                    ],
                    'irrep': 'E21hpp',
                    'module': 'double/2C11h#/invariants/binary/semi_invariants/42'
                }
            ]
        },
        'molien': {'irreps': 'double/2C11h#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D11h-C11h#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D11h-C11h#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D11h-C11h.json.gz',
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E19hp',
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E21hp',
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E19hpp',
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'E21hpp',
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 3]}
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
                    'electric': {'denominator': [2, 11], 'numerator': [4, 0, 5, 0, 1, 0, 0, 0, 0, 3, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 3, 0, 3, 0, 0, 0, 0, 1, 0, 5, 0, 4]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 7, 0, 3, 0, 0, 0, 0, 1, 0, 5]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 5, 0, 1, 0, 0, 0, 0, 3, 0, 7]}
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
            44,
            45,
            46,
            47,
            50,
            51,
            54,
            55,
            58,
            59,
            62,
            63,
            64,
            65,
            60,
            61,
            56,
            57,
            52,
            53,
            48,
            49
        ]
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
            'class': 'C2',
            'elements': [22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43],
            'sign': -1
        },
        {'class': 'sh', 'elements': [44, 45], 'sign': 1},
        {'class': 'S11', 'elements': [46, 48], 'sign': 1},
        {'class': 'bS11', 'elements': [47, 49], 'sign': 1},
        {'class': 'S119', 'elements': [50, 52], 'sign': 1},
        {'class': 'bS119', 'elements': [51, 53], 'sign': 1},
        {'class': 'S113', 'elements': [54, 56], 'sign': 1},
        {'class': 'bS113', 'elements': [55, 57], 'sign': 1},
        {'class': 'S117', 'elements': [58, 60], 'sign': 1},
        {'class': 'bS117', 'elements': [59, 61], 'sign': 1},
        {'class': 'S115', 'elements': [62, 64], 'sign': 1},
        {'class': 'bS115', 'elements': [63, 65], 'sign': 1},
        {
            'class': 'sv',
            'elements': [66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87],
            'sign': -1
        }
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D11h#/spin_orbitals',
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
                                'corepresentation': 'E19hp',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': 'E21hp',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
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
                                'corepresentation': 'E19hpp',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': 'E21hpp',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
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
                                'corepresentation': 'E21hp',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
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
                                'corepresentation': 'E21hpp',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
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
                                'corepresentation': 'E19hp',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': 'E21hp',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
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
                                'corepresentation': 'E19hpp',
                                'dim': 1,
                                'from': {'irrep': 'E19h', 'kappa': 1},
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
                                'corepresentation': 'E21hpp',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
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
                                'corepresentation': 'E15hp',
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
                                'corepresentation': 'E17hp',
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
                                'corepresentation': 'E15hpp',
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
                                'corepresentation': 'E17hpp',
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
                                'corepresentation': 'E21hp',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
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
                                'corepresentation': 'E21hpp',
                                'dim': 1,
                                'from': {'irrep': 'E21h', 'kappa': 1},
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
                                'corepresentation': 'E17hp',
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
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E19hp',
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
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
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
                                'corepresentation': 'E19hpp',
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
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E19hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E19hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E19h',
            'terms': [
                {'corepresentation': 'E19hp', 'multiplicity': 1},
                {'corepresentation': 'E19hpp', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E21hp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E21hpp',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E21h',
            'terms': [
                {'corepresentation': 'E21hp', 'multiplicity': 1},
                {'corepresentation': 'E21hpp', 'multiplicity': 1}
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
                    'corepresentation': 'E19hp',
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
                    'corepresentation': 'E19hpp',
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
                    'corepresentation': 'E19hp',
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
                    'corepresentation': 'E21hp',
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
                    'corepresentation': 'E19hpp',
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
                    'corepresentation': 'E21hpp',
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
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D11h#/subduction_basis',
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
                'E19hp': 0,
                'E19hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E21hp': 0,
                'E21hpp': 0,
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
                'E19hp': 0,
                'E19hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E21hp': 0,
                'E21hpp': 0,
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
                'E19hp': 0,
                'E19hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E21hp': 0,
                'E21hpp': 0,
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
                'E19hp': 0,
                'E19hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E21hp': 0,
                'E21hpp': 0,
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
                'E19hp': 0,
                'E19hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E21hp': 0,
                'E21hpp': 0,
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
                'E19hp': 0,
                'E19hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E21hp': 0,
                'E21hpp': 0,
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
                'E19hp': 0,
                'E19hpp': 0,
                'E1hp': 1,
                'E1hpp': 1,
                'E21hp': 0,
                'E21hpp': 0,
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
                'E17hp': 0,
                'E17hpp': 0,
                'E19hp': 0,
                'E19hpp': 0,
                'E1hp': 0,
                'E1hpp': 0,
                'E21hp': 1,
                'E21hpp': 1,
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
                'E19hp': 1,
                'E19hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E21hp': 1,
                'E21hpp': 1,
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
                'E17hp': 1,
                'E17hpp': 1,
                'E19hp': 1,
                'E19hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E21hp': 1,
                'E21hpp': 1,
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
                'E19hp': 1,
                'E19hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E21hp': 1,
                'E21hpp': 1,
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
                'E19hp': 1,
                'E19hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E21hp': 1,
                'E21hpp': 1,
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
                'E19hp': 1,
                'E19hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E21hp': 1,
                'E21hpp': 1,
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
                'E19hp': 1,
                'E19hpp': 1,
                'E1hp': 0,
                'E1hpp': 0,
                'E21hp': 1,
                'E21hpp': 1,
                'E3hp': 0,
                'E3hpp': 0,
                'E5hp': 0,
                'E5hpp': 0,
                'E7hp': 0,
                'E7hpp': 0,
                'E9hp': 1,
                'E9hpp': 1
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D11h-C11h#/subgroup_lattice',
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
                'class_size': 22,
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
                'class_size': 22,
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
                'class_size': 11,
                'covers': ['n01', 'n02'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n07',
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
                'class_size': 11,
                'covers': ['n01', 'n03'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n07',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n01',
                'class_size': 11,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n07',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 11,
                'record': 'double/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01', 'n08'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 22,
                'record': 'double/2C11#',
                'symbol': '2C_11'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n02', 'n08'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n12',
                'order': 22,
                'record': 'magnetic-double/D11-C11#',
                'symbol': 'D_11(C_11)'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n03', 'n08'],
                'id': 'n11',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n14',
                'order': 22,
                'record': 'magnetic-double/C11v-C11#',
                'symbol': 'C_11v(C_11)'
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
                'order': 44,
                'record': 'magnetic-double/2D11-C11#',
                'symbol': '2D_11(C_11)'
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
                'order': 44,
                'record': 'double/2C11h#',
                'symbol': '2C_11h'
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
                'order': 44,
                'record': 'magnetic-double/2C11v-C11#',
                'symbol': '2C_11v(C_11)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n07', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n15',
                'order': 88,
                'record': 'magnetic-double/2D11h-C11h#',
                'symbol': '2D_11h(C_11h)'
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
            'symmetrized_square': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E7hp',
            'symmetrized_cube': [{'corepresentation': 'E21hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E9hp',
            'symmetrized_cube': [{'corepresentation': 'E17hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E11hp',
            'symmetrized_cube': [{'corepresentation': 'E11hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'App', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E13hp',
            'symmetrized_cube': [{'corepresentation': 'E5hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E15hp',
            'symmetrized_cube': [{'corepresentation': 'E1hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E17hp',
            'symmetrized_cube': [{'corepresentation': 'E7hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E19hp',
            'symmetrized_cube': [{'corepresentation': 'E13hpp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E21hp',
            'symmetrized_cube': [{'corepresentation': 'E19hpp', 'multiplicity': 1}],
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
            'symmetrized_square': [{'corepresentation': '2E5pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E7hpp',
            'symmetrized_cube': [{'corepresentation': 'E21hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E4pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E9hpp',
            'symmetrized_cube': [{'corepresentation': 'E17hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E11hpp',
            'symmetrized_cube': [{'corepresentation': 'E11hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'App', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E13hpp',
            'symmetrized_cube': [{'corepresentation': 'E5hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E2pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E15hpp',
            'symmetrized_cube': [{'corepresentation': 'E1hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E4pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E17hpp',
            'symmetrized_cube': [{'corepresentation': 'E7hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E5pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E19hpp',
            'symmetrized_cube': [{'corepresentation': 'E13hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3pp', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'E21hpp',
            'symmetrized_cube': [{'corepresentation': 'E19hp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1pp', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C11h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D11h-C11h#/corepresentations',
    'vector_products': 'magnetic/D11h-C11h#/fusion',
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
            'level': 'E19hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
            'level': 'E21hp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
            'level': 'E19hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
            'level': 'E21hpp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2]
                },
                'axial_odd': {
                    'denominator': [1, 2, 22],
                    'numerator': [2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [4, 3, 5, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 5, 3, 4]
                },
                'axial_odd': {
                    'denominator': [1, 2, 22],
                    'numerator': [4, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [4, 0, 5, 0, 1, 0, 0, 0, 0, 3, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 11], 'numerator': [4, 0, 5, 0, 1, 0, 0, 0, 0, 3, 0, 3]}
            }
        }
    ]
}
