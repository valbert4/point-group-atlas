# 2D4h-C4h (2D_4h(C_4h)): data/json/2D4h-C4h.json as a Python dict of SymPy values.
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
            'class': 'C2pp',
            'element_order': 2,
            'inverse_class': 'C2pp',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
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
            'Ag',
            'Bg',
            '1E1g',
            '2E1g',
            'Au',
            'Bu',
            '1E1u',
            '2E1u',
            '1E1hg',
            '2E1hg',
            '1E3hg',
            '2E3hg',
            '1E1hu',
            '2E1hu',
            '1E3hu',
            '2E3hu'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C4h#/clebsch_gordan/products/99/couplings/0',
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C4'],
            ['bC4'],
            ['C2'],
            ['bC2'],
            ['C43'],
            ['bC43'],
            ['i'],
            ['bi'],
            ['sh'],
            ['bsh'],
            ['S4'],
            ['bS4'],
            ['S43'],
            ['bS43']
        ],
        'rows': [['1E1hg'], ['2E1hg'], ['1E3hg'], ['2E3hg'], ['1E1hu'], ['2E1hu'], ['1E3hu'], ['2E3hu']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E3hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E3hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1hu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1hu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E3hu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E3hu'
        }
    ],
    'frame': 'magnetic/D4h-C4h#/frame',
    'fusion': {
        'corepresentations': [
            'Ag',
            'Bg',
            '1E1g',
            '2E1g',
            'Au',
            'Bu',
            '1E1u',
            '2E1u',
            '1E1hg',
            '2E1hg',
            '1E3hg',
            '2E3hg',
            '1E1hu',
            '2E1hu',
            '1E3hu',
            '2E3hu'
        ],
        'products': [
            {
                'a': 'Ag',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E1hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E3hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E3hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E3hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '2E1hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '1E3hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '2E3hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '2E3hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D4h#',
        'H': 'double/2C4h#',
        'abstract_type': 'Z_2 x Dih(16)',
        'centralizer': {'normalizer_index': 16, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D4h-C4h#',
        'gap_smallgroup_id': [32, 39],
        'hermann_mauguin': "^d4/mm'm'",
        'magnetic_type': 'III',
        'node': 'n23',
        'normalizer': {'index': 4, 'symbol': "2D_8h1'"},
        'symbol': '2D_4h(C_4h)',
        'symmetry_number': 'rotation/D4h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 8},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 8}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 16,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [8, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2C4h#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4}
                    ],
                    'irrep': 'Bg',
                    'module': 'double/2C4h#/invariants/binary/semi_invariants/0'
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
                            'degree': 6
                        }
                    ],
                    'irrep': '1E1g',
                    'module': 'double/2C4h#/invariants/binary/semi_invariants/1'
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
                            'degree': 6
                        }
                    ],
                    'irrep': '2E1g',
                    'module': 'double/2C4h#/invariants/binary/semi_invariants/2'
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
                            'degree': 7
                        }
                    ],
                    'irrep': '1E1hg',
                    'module': 'double/2C4h#/invariants/binary/semi_invariants/3'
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
                            'degree': 7
                        }
                    ],
                    'irrep': '2E1hg',
                    'module': 'double/2C4h#/invariants/binary/semi_invariants/4'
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
                            'degree': 5
                        }
                    ],
                    'irrep': '1E3hg',
                    'module': 'double/2C4h#/invariants/binary/semi_invariants/5'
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
                            'degree': 5
                        }
                    ],
                    'irrep': '2E3hg',
                    'module': 'double/2C4h#/invariants/binary/semi_invariants/6'
                }
            ]
        },
        'molien': {'irreps': 'double/2C4h#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D4h-C4h#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D4h-C4h#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D4h-C4h.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E1hg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E1hg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E3hg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E3hg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E1hu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E1hu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E3hu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E3hu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [{'irrep': 'A1g', 'multiplicity': 2}, {'irrep': 'E1g', 'multiplicity': 1}]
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
                    'electric': {'count': [2, 0, 3, 0, 6]},
                    'electric-toroidal': {'count': [0, 1, 0, 2, 0]},
                    'magnetic': {'count': [0, 3, 0, 4, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [2, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 1, 0, 1, 0, 2]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 3, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 1, 0, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 4},
                        {'irrep': 'B1g', 'multiplicity': 2},
                        {'irrep': 'B2g', 'multiplicity': 2},
                        {'irrep': 'E1g', 'multiplicity': 4}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 12,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [4, 0, 12, 0, 20]},
                    'electric-toroidal': {'count': [0, 4, 0, 12, 0]},
                    'magnetic': {'count': [0, 8, 0, 16, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 8, 0, 16]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [4, 0, 4]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 4, 0, 4]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 8]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 8]}
                }
            }
        ]
    },
    'level_operators': [],
    'monomorphism': {'map': [0, 1, 2, 3, 6, 7, 4, 5, 16, 17, 18, 19, 20, 21, 22, 23]},
    'representative': 8,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C4', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC4', 'elements': [3, 5], 'sign': 1},
        {'class': 'C2', 'elements': [6, 7], 'sign': 1},
        {'class': 'C2p', 'elements': [8, 9, 10, 11], 'sign': -1},
        {'class': 'C2pp', 'elements': [12, 13, 14, 15], 'sign': -1},
        {'class': 'i', 'elements': [16], 'sign': 1},
        {'class': 'bi', 'elements': [17], 'sign': 1},
        {'class': 'sh', 'elements': [18, 19], 'sign': 1},
        {'class': 'S4', 'elements': [20, 22], 'sign': 1},
        {'class': 'bS4', 'elements': [21, 23], 'sign': 1},
        {'class': 'sv', 'elements': [24, 25, 26, 27], 'sign': -1},
        {'class': 'sd', 'elements': [28, 29, 30, 31], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D4h#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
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
                                'corepresentation': '2E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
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
                        'orbital_id': 'A1g'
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
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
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
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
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
                        'orbital_id': 'A2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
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
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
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
                                'corepresentation': '1E3hu',
                                'dim': 1,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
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
                                'corepresentation': '2E3hu',
                                'dim': 1,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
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
                            }
                        ],
                        'orbital_id': 'E1u'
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
                                'corepresentation': '1E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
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
                                'corepresentation': '2E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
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
                        'orbital_id': 'A1g'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E3hg',
                                'dim': 1,
                                'from': {'irrep': 'E3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E3hg',
                                'dim': 1,
                                'from': {'irrep': 'E3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B1g'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E3hg',
                                'dim': 1,
                                'from': {'irrep': 'E3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E3hg',
                                'dim': 1,
                                'from': {'irrep': 'E3hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2g'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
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
                                'corepresentation': '2E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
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
                                'corepresentation': '1E3hg',
                                'dim': 1,
                                'from': {'irrep': 'E3hg', 'kappa': 1},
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
                                'corepresentation': '2E3hg',
                                'dim': 1,
                                'from': {'irrep': 'E3hg', 'kappa': 1},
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
                        'orbital_id': 'E1g'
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
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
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
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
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
                        'orbital_id': 'A2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E3hu',
                                'dim': 1,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E3hu',
                                'dim': 1,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B1u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E3hu',
                                'dim': 1,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E3hu',
                                'dim': 1,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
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
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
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
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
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
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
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
                                'corepresentation': '1E3hu',
                                'dim': 1,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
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
                                'corepresentation': '1E3hu',
                                'dim': 1,
                                'from': {'irrep': 'E3hu', 'kappa': 2},
                                'kappa': 2,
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
                                'corepresentation': '2E3hu',
                                'dim': 1,
                                'from': {'irrep': 'E3hu', 'kappa': 1},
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
                                'corepresentation': '2E3hu',
                                'dim': 1,
                                'from': {'irrep': 'E3hu', 'kappa': 2},
                                'kappa': 2,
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
                        'orbital_id': 'E1u'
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
                    'corepresentation': '1E1hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E1hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E1hg',
            'terms': [
                {'corepresentation': '1E1hg', 'multiplicity': 1},
                {'corepresentation': '2E1hg', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E3hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E3hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E3hg',
            'terms': [
                {'corepresentation': '1E3hg', 'multiplicity': 1},
                {'corepresentation': '2E3hg', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E1hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E1hu',
            'terms': [
                {'corepresentation': '1E1hu', 'multiplicity': 1},
                {'corepresentation': '2E1hu', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E3hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E3hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E3hu',
            'terms': [
                {'corepresentation': '1E3hu', 'multiplicity': 1},
                {'corepresentation': '2E3hu', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 132,
            'blocks': [
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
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
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -21}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 1},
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
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E3hg',
                    'dim': 1,
                    'from': {'irrep': 'E3hg', 'kappa': 6},
                    'kappa': 6,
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
        'from': 'double/2D4h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 0,
                '1E3hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 0,
                '2E3hu': 0
            },
            {
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0
            },
            {
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 2,
                '1E3hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 2,
                '2E3hu': 0
            },
            {
                '1E1hg': 2,
                '1E1hu': 0,
                '1E3hg': 2,
                '1E3hu': 0,
                '2E1hg': 2,
                '2E1hu': 0,
                '2E3hg': 2,
                '2E3hu': 0
            },
            {
                '1E1hg': 3,
                '1E1hu': 0,
                '1E3hg': 2,
                '1E3hu': 0,
                '2E1hg': 3,
                '2E1hu': 0,
                '2E3hg': 2,
                '2E3hu': 0
            },
            {
                '1E1hg': 3,
                '1E1hu': 0,
                '1E3hg': 3,
                '1E3hu': 0,
                '2E1hg': 3,
                '2E1hu': 0,
                '2E3hg': 3,
                '2E3hu': 0
            },
            {
                '1E1hg': 3,
                '1E1hu': 0,
                '1E3hg': 4,
                '1E3hu': 0,
                '2E1hg': 3,
                '2E1hu': 0,
                '2E3hg': 4,
                '2E3hu': 0
            }
        ],
        'twoJ_max': 13,
        'u': [
            {
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 0,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 0
            },
            {
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1
            },
            {
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 2,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 2
            },
            {
                '1E1hg': 0,
                '1E1hu': 2,
                '1E3hg': 0,
                '1E3hu': 2,
                '2E1hg': 0,
                '2E1hu': 2,
                '2E3hg': 0,
                '2E3hu': 2
            },
            {
                '1E1hg': 0,
                '1E1hu': 3,
                '1E3hg': 0,
                '1E3hu': 2,
                '2E1hg': 0,
                '2E1hu': 3,
                '2E3hg': 0,
                '2E3hu': 2
            },
            {
                '1E1hg': 0,
                '1E1hu': 3,
                '1E3hg': 0,
                '1E3hu': 3,
                '2E1hg': 0,
                '2E1hu': 3,
                '2E3hg': 0,
                '2E3hu': 3
            },
            {
                '1E1hg': 0,
                '1E1hu': 3,
                '1E3hg': 0,
                '1E3hu': 4,
                '2E1hg': 0,
                '2E1hu': 3,
                '2E3hg': 0,
                '2E3hu': 4
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D4h-C4h#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n37',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n37',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n37',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n37',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n26',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n26',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n28',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n28',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n37',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n37',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n37',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n37',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n26',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n26',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n28',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n28',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n37',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n26',
                'class_size': 2,
                'covers': ['n01', 'n02'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n33',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n28',
                'class_size': 2,
                'covers': ['n01', 'n03'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n35',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n37',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n37',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n37',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n26',
                'class_size': 2,
                'covers': ['n01', 'n06'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n33',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n28',
                'class_size': 2,
                'covers': ['n01', 'n07'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n35',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n26',
                'class_size': 4,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n15',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n26',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n26',
                'class_size': 4,
                'covers': ['n02', 'n05', 'n06'],
                'id': 'n16',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n26',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n28',
                'class_size': 4,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n17',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n28',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n28',
                'class_size': 4,
                'covers': ['n03', 'n05', 'n07'],
                'id': 'n18',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n28',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n08'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n37',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n08', 'n09'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n37',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n08', 'n10'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n37',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n08', 'n11', 'n12'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n37',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n08'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n37',
                'order': 8,
                'record': 'double/2S4#',
                'symbol': '2S_4'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n08', 'n13'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n37',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n08', 'n14'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n37',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n26',
                'class_size': 2,
                'covers': ['n09', 'n11', 'n13', 'n15', 'n16'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n33',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 2,
                'covers': ['n09', 'n12', 'n13'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n33',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n28',
                'class_size': 2,
                'covers': ['n10', 'n11', 'n14', 'n17', 'n18'],
                'id': 'n28',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n35',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 2,
                'covers': ['n10', 'n12', 'n14'],
                'id': 'n29',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n35',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n19', 'n20', 'n21'],
                'id': 'n30',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n37',
                'order': 16,
                'record': 'magnetic-double/2D4-C4#',
                'symbol': '2D_4(C_4)'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n19', 'n22', 'n23'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n37',
                'order': 16,
                'record': 'double/2C4h#',
                'symbol': '2C_4h'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n19', 'n24', 'n25'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n37',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n20', 'n22', 'n24', 'n26', 'n27'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n37',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n20', 'n23', 'n25'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n37',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n21', 'n22', 'n25', 'n28', 'n29'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n37',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n21', 'n23', 'n24'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n37',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n30', 'n31', 'n32', 'n33', 'n34', 'n35', 'n36'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n37',
                'order': 32,
                'record': 'magnetic-double/2D4h-C4h#',
                'symbol': '2D_4h(C_4h)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1hg',
            'symmetrized_cube': [{'corepresentation': '1E3hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1hg',
            'symmetrized_cube': [{'corepresentation': '2E3hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E3hg',
            'symmetrized_cube': [{'corepresentation': '1E1hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3hg',
            'symmetrized_cube': [{'corepresentation': '2E1hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1hu',
            'symmetrized_cube': [{'corepresentation': '1E3hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1hu',
            'symmetrized_cube': [{'corepresentation': '2E3hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E3hu',
            'symmetrized_cube': [{'corepresentation': '1E1hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3hu',
            'symmetrized_cube': [{'corepresentation': '2E1hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1g', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C4h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D4h-C4h#/corepresentations',
    'vector_products': 'magnetic/D4h-C4h#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E1hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E3hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E3hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E1hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E3hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E3hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 11, '1,3': 0, '2,1': 0, '2,2': 22, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 6, '1,2': 11, '1,3': 17, '2,1': 11, '2,2': 22, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 11, '2,2': 22, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 13, '2,1': 0, '2,2': 22, '3,1': 13},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [2, 1, 1, 1, 1, 2]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [2, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [2, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [2, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 40, '1,3': 0, '2,1': 0, '2,2': 80, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 20, '1,2': 40, '1,3': 64, '2,1': 40, '2,2': 80, '3,1': 64},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 40, '2,2': 80, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 16, '1,2': 0, '1,3': 56, '2,1': 0, '2,2': 80, '3,1': 56},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [4, 0, 4]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [4]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [4, 0, 4]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [4, 0, 4]}
            }
        }
    ]
}
