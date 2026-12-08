# 2D8h-C8h (2D_8h(C_8h)): data/json/2D8h-C8h.json as a Python dict of SymPy values.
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
            '1E2g',
            '2E2g',
            '1E3g',
            '2E3g',
            'Au',
            'Bu',
            '1E1u',
            '2E1u',
            '1E2u',
            '2E2u',
            '1E3u',
            '2E3u',
            '1E1hg',
            '2E1hg',
            '1E3hg',
            '2E3hg',
            '1E5hg',
            '2E5hg',
            '1E7hg',
            '2E7hg',
            '1E1hu',
            '2E1hu',
            '1E3hu',
            '2E3hu',
            '1E5hu',
            '2E5hu',
            '1E7hu',
            '2E7hu'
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/7/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/9/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/10/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/31/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/32/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/34/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/39/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/40/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/42/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/47/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/48/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/49/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/55/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/56/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/57/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/127/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/128/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/129/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/130/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/135/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/136/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/137/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/138/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/159/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/160/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/162/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/167/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/168/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/170/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/175/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/176/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/177/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/179/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/180/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/181/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/183/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/184/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/185/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/186/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/187/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/188/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/189/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/190/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/191/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/192/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/193/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/194/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/196/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/215/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/216/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/217/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/219/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/220/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/221/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/222/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/223/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/224/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/225/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/226/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/227/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/228/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/229/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/230/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/231/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/232/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/233/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/234/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/235/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/236/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/237/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/238/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/239/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/240/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/241/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/242/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/243/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/244/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/245/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/246/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/247/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/248/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/249/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/250/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/251/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/252/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/253/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/254/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/255/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/256/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/257/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/258/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/259/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/260/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/261/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/262/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/263/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/264/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/265/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/266/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/267/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/268/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/269/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/270/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/271/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/272/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/273/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/274/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/275/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/276/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/277/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/278/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/279/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/280/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/281/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/282/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/283/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/284/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/285/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/286/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/287/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/288/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/289/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/290/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/291/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/292/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/293/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/294/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/295/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/296/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/297/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/298/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/299/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/300/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/301/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/302/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/303/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/304/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/305/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/306/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/307/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/308/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/309/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/310/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/311/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/312/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/313/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/314/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/315/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/316/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/317/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/318/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/319/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/320/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/321/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/322/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/323/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/324/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/325/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/326/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/327/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/328/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/329/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/330/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/331/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/332/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/333/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/334/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/335/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/336/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/337/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/338/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/339/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/340/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/341/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/342/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/343/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/344/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/345/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/346/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/347/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/348/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/349/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/350/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/351/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/352/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/353/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/354/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/355/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/356/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/357/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/358/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/359/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/360/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/361/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/362/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/363/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/364/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/365/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/366/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/367/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/368/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/369/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/370/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/371/couplings/0',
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
                        'pointer': 'double/2C8h#/clebsch_gordan/products/372/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/373/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/374/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/375/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/376/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/377/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/378/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/379/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/380/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/381/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hu',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/382/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hu',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/383/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/384/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/385/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hu',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/386/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/387/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/388/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/389/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/390/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C8h#/clebsch_gordan/products/391/couplings/0',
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C8'],
            ['bC8'],
            ['C4'],
            ['bC4'],
            ['C83'],
            ['bC83'],
            ['C2'],
            ['bC2'],
            ['C85'],
            ['bC85'],
            ['C43'],
            ['bC43'],
            ['C87'],
            ['bC87'],
            ['i'],
            ['bi'],
            ['sh'],
            ['bsh'],
            ['S8'],
            ['bS8'],
            ['S4'],
            ['bS4'],
            ['S83'],
            ['bS83'],
            ['S85'],
            ['bS85'],
            ['S43'],
            ['bS43'],
            ['S87'],
            ['bS87']
        ],
        'rows': [
            ['1E1hg'],
            ['2E1hg'],
            ['1E3hg'],
            ['2E3hg'],
            ['1E5hg'],
            ['2E5hg'],
            ['1E7hg'],
            ['2E7hg'],
            ['1E1hu'],
            ['2E1hu'],
            ['1E3hu'],
            ['2E3hu'],
            ['1E5hu'],
            ['2E5hu'],
            ['1E7hu'],
            ['2E7hu']
        ]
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
            'irrep': '1E5hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E5hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E7hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E7hg'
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
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E5hu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E5hu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E7hu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E7hu'
        }
    ],
    'frame': 'magnetic/D8h-C8h#/frame',
    'fusion': {
        'corepresentations': [
            'Ag',
            'Bg',
            '1E1g',
            '2E1g',
            '1E2g',
            '2E2g',
            '1E3g',
            '2E3g',
            'Au',
            'Bu',
            '1E1u',
            '2E1u',
            '1E2u',
            '2E2u',
            '1E3u',
            '2E3u',
            '1E1hg',
            '2E1hg',
            '1E3hg',
            '2E3hg',
            '1E5hg',
            '2E5hg',
            '1E7hg',
            '2E7hg',
            '1E1hu',
            '2E1hu',
            '1E3hu',
            '2E3hu',
            '1E5hu',
            '2E5hu',
            '1E7hu',
            '2E7hu'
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
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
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
                'a': 'Ag',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E7hu',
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
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E7hu',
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
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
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
                'a': 'Au',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E7hu',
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
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E7hu',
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
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E7hg',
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
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E3hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E5hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E5hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E5hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E7hu',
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
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '2E3hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '1E5hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '2E5hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '2E5hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hu',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '2E7hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D8h#',
        'H': 'double/2C8h#',
        'abstract_type': 'Z_2 x Dih(32)',
        'centralizer': {'normalizer_index': 32, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D8h-C8h#',
        'gap_smallgroup_id': [64, 186],
        'hermann_mauguin': "^d8/mm'm'",
        'magnetic_type': 'III',
        'node': 'n34',
        'normalizer': {'index': 4, 'symbol': "2D_16h1'"},
        'symbol': '2D_8h(C_8h)',
        'symmetry_number': 'rotation/D8h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 16},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 16}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 32,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [16, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2C8h#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 8}
                    ],
                    'irrep': 'Bg',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/0'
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
                            'degree': 14
                        }
                    ],
                    'irrep': '1E1g',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/1'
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
                            'degree': 14
                        }
                    ],
                    'irrep': '2E1g',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/2'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 12}
                    ],
                    'irrep': '1E2g',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/3'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 12}
                    ],
                    'irrep': '2E2g',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/4'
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
                            'degree': 10
                        }
                    ],
                    'irrep': '1E3g',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/5'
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
                            'degree': 10
                        }
                    ],
                    'irrep': '2E3g',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/6'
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
                            'degree': 15
                        }
                    ],
                    'irrep': '1E1hg',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/7'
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
                            'degree': 15
                        }
                    ],
                    'irrep': '2E1hg',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/8'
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
                            'degree': 13
                        }
                    ],
                    'irrep': '1E3hg',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/9'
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
                            'degree': 13
                        }
                    ],
                    'irrep': '2E3hg',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/10'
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
                            'degree': 11
                        }
                    ],
                    'irrep': '1E5hg',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/11'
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
                            'degree': 11
                        }
                    ],
                    'irrep': '2E5hg',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/12'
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
                            'degree': 9
                        }
                    ],
                    'irrep': '1E7hg',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/13'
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
                            'degree': 9
                        }
                    ],
                    'irrep': '2E7hg',
                    'module': 'double/2C8h#/invariants/binary/semi_invariants/14'
                }
            ]
        },
        'molien': {'irreps': 'double/2C8h#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D8h-C8h#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D8h-C8h#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D8h-C8h.json.gz',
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E5hg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E5hg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E7hg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E7hg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E5hu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E5hu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E7hu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E7hu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'count': [2, 0, 3, 0, 3]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 1, 0, 0, 0, 0, 0, 1, 0, 2]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 3, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 4},
                        {'irrep': 'E1g', 'multiplicity': 3},
                        {'irrep': 'E2g', 'multiplicity': 2},
                        {'irrep': 'E3g', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 8], 'numerator': [4, 0, 5, 0, 1, 0, 3, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 3, 0, 3, 0, 1, 0, 5, 0, 4]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 7, 0, 3, 0, 1, 0, 5]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 5, 0, 1, 0, 3, 0, 7]}
                }
            }
        ]
    },
    'level_operators': [],
    'monomorphism': {
        'map': [0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 12, 13, 8, 9, 4, 5, 32, 33, 34, 35, 36, 37, 40, 41, 44, 45, 46, 47, 42, 43, 38, 39]
    },
    'representative': 16,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C8', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC8', 'elements': [3, 5], 'sign': 1},
        {'class': 'C4', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC4', 'elements': [7, 9], 'sign': 1},
        {'class': 'C83', 'elements': [10, 12], 'sign': 1},
        {'class': 'bC83', 'elements': [11, 13], 'sign': 1},
        {'class': 'C2', 'elements': [14, 15], 'sign': 1},
        {'class': 'C2p', 'elements': [16, 17, 18, 19, 20, 21, 22, 23], 'sign': -1},
        {'class': 'C2pp', 'elements': [24, 25, 26, 27, 28, 29, 30, 31], 'sign': -1},
        {'class': 'i', 'elements': [32], 'sign': 1},
        {'class': 'bi', 'elements': [33], 'sign': 1},
        {'class': 'sh', 'elements': [34, 35], 'sign': 1},
        {'class': 'S8', 'elements': [36, 38], 'sign': 1},
        {'class': 'bS8', 'elements': [37, 39], 'sign': 1},
        {'class': 'S4', 'elements': [40, 42], 'sign': 1},
        {'class': 'bS4', 'elements': [41, 43], 'sign': 1},
        {'class': 'S83', 'elements': [44, 46], 'sign': 1},
        {'class': 'bS83', 'elements': [45, 47], 'sign': 1},
        {'class': 'sv', 'elements': [48, 49, 50, 51, 52, 53, 54, 55], 'sign': -1},
        {'class': 'sd', 'elements': [56, 57, 58, 59, 60, 61, 62, 63], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D8h#/spin_orbitals',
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
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_xy', 'twoMs': -1}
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
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E5hg',
                                'dim': 1,
                                'from': {'irrep': 'E5hg', 'kappa': 1},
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
                                'corepresentation': '2E5hg',
                                'dim': 1,
                                'from': {'irrep': 'E5hg', 'kappa': 1},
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
                        'orbital_id': 'E2g'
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
                            }
                        ],
                        'orbital_id': 'E1u'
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
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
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
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E5hu',
                                'dim': 1,
                                'from': {'irrep': 'E5hu', 'kappa': 1},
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
                                'corepresentation': '2E5hu',
                                'dim': 1,
                                'from': {'irrep': 'E5hu', 'kappa': 1},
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
                            }
                        ],
                        'orbital_id': 'E2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E5hu',
                                'dim': 1,
                                'from': {'irrep': 'E5hu', 'kappa': 1},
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
                                'corepresentation': '2E5hu',
                                'dim': 1,
                                'from': {'irrep': 'E5hu', 'kappa': 1},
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
                                'corepresentation': '1E7hu',
                                'dim': 1,
                                'from': {'irrep': 'E7hu', 'kappa': 1},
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
                                'corepresentation': '2E7hu',
                                'dim': 1,
                                'from': {'irrep': 'E7hu', 'kappa': 1},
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
                            }
                        ],
                        'orbital_id': 'E3u'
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
                    'corepresentation': '1E5hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E5hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E5hg',
            'terms': [
                {'corepresentation': '1E5hg', 'multiplicity': 1},
                {'corepresentation': '2E5hg', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E7hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E7hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E7hg',
            'terms': [
                {'corepresentation': '1E7hg', 'multiplicity': 1},
                {'corepresentation': '2E7hg', 'multiplicity': 1}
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
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E5hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E5hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E5hu',
            'terms': [
                {'corepresentation': '1E5hu', 'multiplicity': 1},
                {'corepresentation': '2E5hu', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E7hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E7hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E7hu',
            'terms': [
                {'corepresentation': '1E7hu', 'multiplicity': 1},
                {'corepresentation': '2E7hu', 'multiplicity': 1}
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
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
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
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 21}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 1},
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
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5hg',
                    'dim': 1,
                    'from': {'irrep': 'E5hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -21}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '1E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 1},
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
                    'corepresentation': '2E7hg',
                    'dim': 1,
                    'from': {'irrep': 'E7hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D8h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 0,
                '1E3hu': 0,
                '1E5hg': 0,
                '1E5hu': 0,
                '1E7hg': 0,
                '1E7hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 0,
                '2E3hu': 0,
                '2E5hg': 0,
                '2E5hu': 0,
                '2E7hg': 0,
                '2E7hu': 0
            },
            {
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 0,
                '1E5hu': 0,
                '1E7hg': 0,
                '1E7hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 0,
                '2E5hu': 0,
                '2E7hg': 0,
                '2E7hu': 0
            },
            {
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 1,
                '1E5hu': 0,
                '1E7hg': 0,
                '1E7hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 1,
                '2E5hu': 0,
                '2E7hg': 0,
                '2E7hu': 0
            },
            {
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 1,
                '1E5hu': 0,
                '1E7hg': 1,
                '1E7hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 1,
                '2E5hu': 0,
                '2E7hg': 1,
                '2E7hu': 0
            },
            {
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 1,
                '1E5hu': 0,
                '1E7hg': 2,
                '1E7hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 1,
                '2E5hu': 0,
                '2E7hg': 2,
                '2E7hu': 0
            },
            {
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 2,
                '1E5hu': 0,
                '1E7hg': 2,
                '1E7hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 2,
                '2E5hu': 0,
                '2E7hg': 2,
                '2E7hu': 0
            },
            {
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 2,
                '1E3hu': 0,
                '1E5hg': 2,
                '1E5hu': 0,
                '1E7hg': 2,
                '1E7hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 2,
                '2E3hu': 0,
                '2E5hg': 2,
                '2E5hu': 0,
                '2E7hg': 2,
                '2E7hu': 0
            }
        ],
        'twoJ_max': 13,
        'u': [
            {
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 0,
                '1E5hg': 0,
                '1E5hu': 0,
                '1E7hg': 0,
                '1E7hu': 0,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 0,
                '2E5hg': 0,
                '2E5hu': 0,
                '2E7hg': 0,
                '2E7hu': 0
            },
            {
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 0,
                '1E7hg': 0,
                '1E7hu': 0,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 0,
                '2E7hg': 0,
                '2E7hu': 0
            },
            {
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 1,
                '1E7hg': 0,
                '1E7hu': 0,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 1,
                '2E7hg': 0,
                '2E7hu': 0
            },
            {
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 1,
                '1E7hg': 0,
                '1E7hu': 1,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 1,
                '2E7hg': 0,
                '2E7hu': 1
            },
            {
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 1,
                '1E7hg': 0,
                '1E7hu': 2,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 1,
                '2E7hg': 0,
                '2E7hu': 2
            },
            {
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 2,
                '1E7hg': 0,
                '1E7hu': 2,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 2,
                '2E7hg': 0,
                '2E7hu': 2
            },
            {
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 2,
                '1E5hg': 0,
                '1E5hu': 2,
                '1E7hg': 0,
                '1E7hu': 2,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 2,
                '2E5hg': 0,
                '2E5hu': 2,
                '2E7hg': 0,
                '2E7hu': 2
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D8h-C8h#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n48',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n48',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n48',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n48',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n26',
                'class_size': 8,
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
                'class_size': 8,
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
                'centralizer': 'n48',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n48',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n48',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n48',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n26',
                'class_size': 8,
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
                'class_size': 8,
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
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n48',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n26',
                'class_size': 4,
                'covers': ['n01', 'n02'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n37',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n28',
                'class_size': 4,
                'covers': ['n01', 'n03'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n39',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n48',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n48',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n48',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n26',
                'class_size': 4,
                'covers': ['n01', 'n06'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n37',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n28',
                'class_size': 4,
                'covers': ['n01', 'n07'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n39',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n26',
                'class_size': 8,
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
                'class_size': 8,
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
                'class_size': 8,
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
                'class_size': 8,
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
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n08'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n48',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n11',
                'class_size': 2,
                'covers': ['n08', 'n09'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n44',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 2,
                'covers': ['n08', 'n10'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n46',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n08', 'n11', 'n12'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n48',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n08'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n48',
                'order': 8,
                'record': 'double/2S4#',
                'symbol': '2S_4'
            },
            {
                'centralizer': 'n11',
                'class_size': 2,
                'covers': ['n08', 'n13'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n44',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 2,
                'covers': ['n08', 'n14'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n46',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n26',
                'class_size': 4,
                'covers': ['n09', 'n11', 'n13', 'n15', 'n16'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n37',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 4,
                'covers': ['n09', 'n12', 'n13'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n37',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n28',
                'class_size': 4,
                'covers': ['n10', 'n11', 'n14', 'n17', 'n18'],
                'id': 'n28',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n39',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 4,
                'covers': ['n10', 'n12', 'n14'],
                'id': 'n29',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n39',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n19'],
                'id': 'n30',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n48',
                'order': 16,
                'record': 'double/2C8#',
                'symbol': '2C_8'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n19', 'n20'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n48',
                'order': 16,
                'record': 'magnetic-double/2D4-C4#',
                'symbol': '2D_4(C_4)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n19', 'n21'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n48',
                'order': 16,
                'record': 'magnetic-double/2D4-C4#',
                'symbol': '2D_4(C_4)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n19', 'n22', 'n23'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n48',
                'order': 16,
                'record': 'double/2C4h#',
                'symbol': '2C_4h'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n19'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n48',
                'order': 16,
                'record': 'double/2S8#',
                'symbol': '2S_8'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n19', 'n24'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n48',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n19', 'n25'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n48',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            },
            {
                'centralizer': 'n11',
                'class_size': 2,
                'covers': ['n20', 'n22', 'n24', 'n26', 'n27'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n44',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n11',
                'class_size': 2,
                'covers': ['n20', 'n23', 'n24'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n44',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n11',
                'class_size': 2,
                'covers': ['n21', 'n22', 'n25', 'n28', 'n29'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n46',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n11',
                'class_size': 2,
                'covers': ['n21', 'n23', 'n25'],
                'id': 'n40',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n46',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n30', 'n31', 'n32'],
                'id': 'n41',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n48',
                'order': 32,
                'record': 'magnetic-double/2D8-C8#',
                'symbol': '2D_8(C_8)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n30', 'n33', 'n34'],
                'id': 'n42',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n48',
                'order': 32,
                'record': 'double/2C8h#',
                'symbol': '2C_8h'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n30', 'n35', 'n36'],
                'id': 'n43',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n48',
                'order': 32,
                'record': 'magnetic-double/2C8v-C8#',
                'symbol': '2C_8v(C_8)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n31', 'n33', 'n35', 'n37', 'n38'],
                'id': 'n44',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': True,
                'normalizer': 'n48',
                'order': 32,
                'record': 'magnetic-double/2D4h-C4h#',
                'symbol': '2D_4h(C_4h)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n31', 'n34', 'n36'],
                'id': 'n45',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n48',
                'order': 32,
                'record': 'magnetic-double/2D4d-S8#',
                'symbol': '2D_4d(S_8)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n32', 'n33', 'n36', 'n39', 'n40'],
                'id': 'n46',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n48',
                'order': 32,
                'record': 'magnetic-double/2D4h-C4h#',
                'symbol': '2D_4h(C_4h)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n32', 'n34', 'n35'],
                'id': 'n47',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n48',
                'order': 32,
                'record': 'magnetic-double/2D4d-S8#',
                'symbol': '2D_4d(S_8)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n41', 'n42', 'n43', 'n44', 'n45', 'n46', 'n47'],
                'id': 'n48',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n48',
                'order': 64,
                'record': 'magnetic-double/2D8h-C8h#',
                'symbol': '2D_8h(C_8h)'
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
            'symmetrized_cube': [{'corepresentation': '2E7hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3hg',
            'symmetrized_cube': [{'corepresentation': '1E7hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E5hg',
            'symmetrized_cube': [{'corepresentation': '2E1hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E5hg',
            'symmetrized_cube': [{'corepresentation': '1E1hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E7hg',
            'symmetrized_cube': [{'corepresentation': '1E5hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E7hg',
            'symmetrized_cube': [{'corepresentation': '2E5hg', 'multiplicity': 1}],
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
            'symmetrized_cube': [{'corepresentation': '2E7hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3hu',
            'symmetrized_cube': [{'corepresentation': '1E7hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E5hu',
            'symmetrized_cube': [{'corepresentation': '2E1hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E5hu',
            'symmetrized_cube': [{'corepresentation': '1E1hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E7hu',
            'symmetrized_cube': [{'corepresentation': '1E5hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E7hu',
            'symmetrized_cube': [{'corepresentation': '2E5hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1g', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C8h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D8h-C8h#/corepresentations',
    'vector_products': 'magnetic/D8h-C8h#/fusion',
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
            'level': '1E1hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '2E1hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '1E3hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '2E3hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '1E5hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '2E5hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '1E7hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '2E7hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '1E1hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '2E1hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '1E3hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '2E3hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '1E5hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '2E5hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '1E7hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
            'level': '2E7hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [2, 1, 1, 0, 0, 0, 0, 1, 1, 2]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [2, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [4, 3, 5, 3, 1, 1, 3, 5, 3, 4]},
                'axial_odd': {'denominator': [1, 2, 8], 'numerator': [4, 3, 2, 1, 0, 1, 2, 3]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [4, 0, 5, 0, 1, 0, 3, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [4, 0, 5, 0, 1, 0, 3, 0, 3]}
            }
        }
    ]
}
