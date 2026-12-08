# 2D12h-C12h (2D_12h(C_12h)): data/json/2D12h-C12h.json as a Python dict of SymPy values.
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
            '1E4g',
            '2E4g',
            '1E5g',
            '2E5g',
            'Au',
            'Bu',
            '1E1u',
            '2E1u',
            '1E2u',
            '2E2u',
            '1E3u',
            '2E3u',
            '1E4u',
            '2E4u',
            '1E5u',
            '2E5u',
            '1E1hg',
            '2E1hg',
            '1E3hg',
            '2E3hg',
            '1E5hg',
            '2E5hg',
            '1E7hg',
            '2E7hg',
            '1E9hg',
            '2E9hg',
            '1E11hg',
            '2E11hg',
            '1E1hu',
            '2E1hu',
            '1E3hu',
            '2E3hu',
            '1E5hu',
            '2E5hu',
            '1E7hu',
            '2E7hu',
            '1E9hu',
            '2E9hu',
            '1E11hu',
            '2E11hu'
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/11/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/13/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/15/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/16/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/17/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/18/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/47/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/48/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/49/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/50/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/51/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/52/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/54/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/59/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/60/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/61/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/62/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/63/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/64/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/66/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/71/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/72/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/73/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/74/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/75/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/76/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/77/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/83/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/84/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/85/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/86/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/87/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/88/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/89/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/95/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/96/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/97/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/98/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/100/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/102/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/107/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/108/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/109/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/110/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/112/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/114/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/119/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/120/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/121/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/122/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/123/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/125/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/131/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/132/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/133/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/134/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/135/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/137/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2g',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/143/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/144/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/146/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/148/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/150/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/155/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/156/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/158/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/160/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/162/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3g',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/167/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/168/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/169/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/171/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/173/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/175/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/179/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/180/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/181/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/183/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/184/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/185/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/186/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/187/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/188/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/189/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/190/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3g',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/191/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/192/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/193/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/194/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/196/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4g',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/215/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/216/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/217/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/219/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/220/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/221/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/222/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/223/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/224/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/225/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/226/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/227/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/228/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/229/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/230/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/231/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/232/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/233/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/234/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/235/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/236/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/237/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/238/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4g',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/239/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/240/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/241/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/242/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/243/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/244/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/245/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/246/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/247/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/248/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/249/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/250/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/251/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/252/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/253/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/254/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/255/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/256/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/257/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/258/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/259/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/260/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/261/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/262/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5g',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/263/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/264/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/265/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/266/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/267/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/268/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/269/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/270/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/271/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/272/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/273/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/274/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/275/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/276/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/277/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/278/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/279/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/280/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/281/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/282/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/283/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/284/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/285/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/286/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5g',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/287/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/288/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/289/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/290/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/291/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/292/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/293/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/294/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/295/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/296/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/297/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/298/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/299/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/300/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/301/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/302/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/303/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/304/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/305/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/306/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/307/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/308/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/309/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/310/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/311/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/312/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/313/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/314/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/315/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/316/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/317/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/318/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/319/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/320/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/321/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/322/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/323/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/324/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/325/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/326/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/327/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/328/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/329/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/330/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/331/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/332/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/333/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/334/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/335/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/336/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/337/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/338/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/339/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/340/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/341/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/342/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/343/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/344/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/345/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/346/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/347/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/348/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/349/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/350/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/351/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/352/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/353/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/354/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/355/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/356/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/357/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/358/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/359/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/360/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/361/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/362/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/363/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/364/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/365/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/366/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/367/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/368/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/369/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/370/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/371/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/372/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/373/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/374/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/375/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/376/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/377/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/378/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/379/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/380/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/381/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/382/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/383/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/384/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/385/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/386/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/387/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/388/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/389/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/390/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/391/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/392/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/393/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/394/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/395/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/396/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/397/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/398/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/399/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/400/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/401/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/402/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/403/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/404/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/405/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/406/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/407/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/408/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/409/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/410/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/411/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/412/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/413/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/414/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/415/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/416/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/417/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/418/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/419/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/420/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/421/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/422/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/423/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/424/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/425/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/426/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/427/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/428/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/429/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/430/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2u',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/431/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/432/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/433/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/434/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/435/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/436/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/437/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/438/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/439/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/440/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/441/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/442/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/443/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/444/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/445/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/446/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/447/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/448/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/449/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/450/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/451/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/452/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/453/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/454/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3u',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/455/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/456/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/457/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/458/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/459/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/460/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/461/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/462/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/463/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/464/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/465/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/466/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/467/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/468/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/469/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/470/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/471/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/472/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/473/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/474/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/475/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/476/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/477/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/478/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3u',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/479/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/480/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/481/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/482/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/483/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/484/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/485/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/486/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/487/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/488/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/489/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/490/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/491/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/492/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/493/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/494/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/495/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/496/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/497/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/498/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/499/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/500/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/501/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/502/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E4u',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/503/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/504/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/505/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/506/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/507/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/508/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/509/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/510/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/511/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/512/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/513/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/514/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/515/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/516/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/517/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/518/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/519/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/520/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/521/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/522/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/523/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/524/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/525/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/526/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E4u',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/527/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/528/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/529/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/530/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/531/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/532/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/533/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/534/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/535/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/536/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/537/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/538/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/539/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/540/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/541/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/542/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/543/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/544/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/545/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/546/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/547/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/548/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/549/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/550/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5u',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/551/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/552/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/553/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '2E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/554/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E3hg',
                'couplings': [
                    {
                        'c': '1E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/555/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '2E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/556/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '1E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/557/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/558/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/559/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/560/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/561/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/562/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/563/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/564/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/565/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/566/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/567/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/568/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/569/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/570/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/571/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/572/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/573/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/574/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5u',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/575/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/576/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/577/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/578/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/579/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/580/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/581/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/582/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/583/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/584/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/585/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/586/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/587/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/588/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/589/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/590/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/591/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/592/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/593/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/594/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/595/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/596/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/597/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/598/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/599/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/600/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/601/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/602/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/603/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/604/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/605/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/606/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/607/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/608/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/609/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/610/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/611/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/612/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/613/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/614/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/615/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/616/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/617/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/618/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/619/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/620/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/621/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/622/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/623/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/624/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/625/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/626/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/627/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/628/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/629/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/630/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/631/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/632/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/633/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/634/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/635/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/636/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/637/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/638/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/639/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/640/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/641/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/642/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/643/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/644/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/645/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/646/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/647/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/648/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/649/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/650/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/651/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/652/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/653/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/654/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/655/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/656/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/657/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/658/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/659/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/660/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/661/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/662/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/663/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/664/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/665/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E5hg',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/666/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/667/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/668/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/669/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/670/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/671/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/672/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/673/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/674/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/675/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/676/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/677/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/678/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/679/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/680/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/681/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/682/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/683/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/684/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/685/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E5hg',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/686/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/687/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/688/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/689/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/690/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/691/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/692/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/693/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/694/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/695/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/696/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/697/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/698/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/699/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/700/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/701/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/702/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/703/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/704/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E7hg',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/705/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/706/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/707/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/708/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/709/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/710/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/711/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/712/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/713/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/714/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/715/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/716/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/717/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/718/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/719/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/720/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/721/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/722/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E7hg',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/723/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/724/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/725/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/726/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/727/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/728/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/729/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/730/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/731/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/732/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/733/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/734/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/735/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/736/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/737/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/738/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/739/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '1E9hg',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/740/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/741/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/742/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/743/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/744/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/745/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/746/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/747/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/748/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/749/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/750/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/751/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/752/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/753/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/754/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/755/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '2E9hg',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/756/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/757/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/758/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/759/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/760/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/761/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/762/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/763/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/764/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/765/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/766/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/767/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/768/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/769/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/770/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '1E11hg',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/771/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/772/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/773/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/774/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/775/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/776/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/777/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/778/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/779/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/780/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/781/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/782/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/783/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/784/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '2E11hg',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/785/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/786/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/787/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '2E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/788/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '2E3hu',
                'couplings': [
                    {
                        'c': '1E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/789/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '2E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/790/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '1E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/791/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/792/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/793/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/794/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/795/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/796/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hg',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/797/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/798/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/799/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/800/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/801/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/802/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/803/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/804/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/805/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/806/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/807/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/808/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/809/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/810/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/811/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/812/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/813/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/814/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/815/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/816/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/817/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/818/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/819/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/820/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/821/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/822/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/823/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/824/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/825/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/826/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/827/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/828/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/829/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/830/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/831/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/832/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/833/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/834/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/835/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/836/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/837/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/838/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/839/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hu',
                'b': '1E5hu',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/840/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/841/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/842/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/843/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hu',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/844/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/845/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/846/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/847/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hu',
                'b': '2E5hu',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/848/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/849/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/850/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hu',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/851/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/852/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/853/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/854/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hu',
                'b': '1E7hu',
                'couplings': [
                    {
                        'c': '2E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/855/couplings/0',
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
                        'pointer': 'double/2C12h#/clebsch_gordan/products/856/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hu',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/857/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/858/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/859/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E7hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/860/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hu',
                'b': '2E7hu',
                'couplings': [
                    {
                        'c': '1E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/861/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hu',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/862/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/863/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/864/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E7hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/865/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hu',
                'b': '1E9hu',
                'couplings': [
                    {
                        'c': '2E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/866/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/867/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/868/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E9hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/869/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hu',
                'b': '2E9hu',
                'couplings': [
                    {
                        'c': '1E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/870/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/871/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E9hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/872/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hu',
                'b': '1E11hu',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/873/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E11hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/874/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E11hu',
                'b': '2E11hu',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C12h#/clebsch_gordan/products/875/couplings/0',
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)))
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24)))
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)))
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24)))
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24)))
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)))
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(-1,1),
                Rational(1,1),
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)))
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24)))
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
                Rational(1,1),
                Rational(-1,1),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)))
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)))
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24)))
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8)))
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)))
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24)))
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24)))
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)))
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                Rational(1,1),
                Rational(-1,1),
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)))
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24)))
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
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)))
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
            ['i'],
            ['bi'],
            ['sh'],
            ['bsh'],
            ['S12'],
            ['bS12'],
            ['S6'],
            ['bS6'],
            ['S4'],
            ['bS4'],
            ['S3'],
            ['bS3'],
            ['S125'],
            ['bS125'],
            ['S127'],
            ['bS127'],
            ['S35'],
            ['bS35'],
            ['S43'],
            ['bS43'],
            ['S65'],
            ['bS65'],
            ['S1211'],
            ['bS1211']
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
            ['1E9hg'],
            ['2E9hg'],
            ['1E11hg'],
            ['2E11hg'],
            ['1E1hu'],
            ['2E1hu'],
            ['1E3hu'],
            ['2E3hu'],
            ['1E5hu'],
            ['2E5hu'],
            ['1E7hu'],
            ['2E7hu'],
            ['1E9hu'],
            ['2E9hu'],
            ['1E11hu'],
            ['2E11hu']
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
            'irrep': '1E9hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E9hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E11hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E11hg'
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
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E9hu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E9hu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E11hu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E11hu'
        }
    ],
    'frame': 'magnetic/D12h-C12h#/frame',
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
            '1E4g',
            '2E4g',
            '1E5g',
            '2E5g',
            'Au',
            'Bu',
            '1E1u',
            '2E1u',
            '1E2u',
            '2E2u',
            '1E3u',
            '2E3u',
            '1E4u',
            '2E4u',
            '1E5u',
            '2E5u',
            '1E1hg',
            '2E1hg',
            '1E3hg',
            '2E3hg',
            '1E5hg',
            '2E5hg',
            '1E7hg',
            '2E7hg',
            '1E9hg',
            '2E9hg',
            '1E11hg',
            '2E11hg',
            '1E1hu',
            '2E1hu',
            '1E3hu',
            '2E3hu',
            '1E5hu',
            '2E5hu',
            '1E7hu',
            '2E7hu',
            '1E9hu',
            '2E9hu',
            '1E11hu',
            '2E11hu'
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
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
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
                'a': 'Ag',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E11hu',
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
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2g',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2g',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3g',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3g',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4g',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4g',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5g',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5g',
                'b': '2E11hu',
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
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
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
                'a': 'Au',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E11hu',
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
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E2u',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E2u',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E3u',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E3u',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E4u',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E4u',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E5u',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E3hg',
                'terms': [{'corepresentation': '2E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E3hg',
                'terms': [{'corepresentation': '1E11hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E5hg',
                'terms': [{'corepresentation': '2E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E5hg',
                'terms': [{'corepresentation': '1E9hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E7hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E5hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E11hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E9hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E3hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E7hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E5hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '2E5u',
                'b': '2E11hu',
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
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E11hg',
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
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E11hu',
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
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E9hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E3hg',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E9hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E3hg',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E5hg',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E5hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E5hg',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E5hg',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E5hg',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E7hg',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E9hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E7hg',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E7hg',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E9hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E7hg',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '1E9hg',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '2E9hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E9hg',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '2E9hg',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E9hg',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '1E11hg',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E11hg',
                'b': '2E11hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '2E11hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '2E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '2E3hu',
                'terms': [{'corepresentation': '1E5u', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '1E5hu',
                'terms': [{'corepresentation': '2E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '2E5hu',
                'terms': [{'corepresentation': '1E4u', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E3u', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '1E11hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E11hg',
                'b': '2E11hu',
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
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '2E11hu',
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
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '1E9hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E3hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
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
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '2E9hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '2E3hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '1E5hu',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '2E5hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E5hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hu',
                'b': '2E5hu',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '2E5hu',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hu',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E5hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hu',
                'b': '1E7hu',
                'terms': [{'corepresentation': '2E5g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E7hu',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E4g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hu',
                'b': '2E9hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E7hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hu',
                'b': '2E7hu',
                'terms': [{'corepresentation': '1E5g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hu',
                'b': '1E9hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hu',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E4g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '2E7hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E9hu',
                'b': '1E9hu',
                'terms': [{'corepresentation': '2E3g', 'multiplicity': 1}]
            },
            {
                'a': '1E9hu',
                'b': '2E9hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E9hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E9hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E9hu',
                'b': '2E9hu',
                'terms': [{'corepresentation': '1E3g', 'multiplicity': 1}]
            },
            {
                'a': '2E9hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '2E9hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 1}]
            },
            {
                'a': '1E11hu',
                'b': '1E11hu',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E11hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '2E11hu',
                'b': '2E11hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D12h#',
        'H': 'double/2C12h#',
        'abstract_type': 'Z_2 x Dih(48)',
        'centralizer': {'normalizer_index': 48, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D12h-C12h#',
        'gap_smallgroup_id': [96, 110],
        'hermann_mauguin': "^d12/mm'm'",
        'magnetic_type': 'III',
        'node': 'n53',
        'normalizer': {'index': 4, 'symbol': "2D_24h1'"},
        'symbol': '2D_12h(C_12h)',
        'symmetry_number': 'rotation/D12h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 24}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 48,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [24, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2C12h#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 12}
                    ],
                    'irrep': 'Bg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/0'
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
                            'degree': 22
                        }
                    ],
                    'irrep': '1E1g',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/1'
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
                            'degree': 22
                        }
                    ],
                    'irrep': '2E1g',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/2'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 20}
                    ],
                    'irrep': '1E2g',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/3'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 20}
                    ],
                    'irrep': '2E2g',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/4'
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
                            'degree': 18
                        }
                    ],
                    'irrep': '1E3g',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/5'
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
                            'degree': 18
                        }
                    ],
                    'irrep': '2E3g',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/6'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 16}
                    ],
                    'irrep': '1E4g',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/7'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 16}
                    ],
                    'irrep': '2E4g',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/8'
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
                            'degree': 14
                        }
                    ],
                    'irrep': '1E5g',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/9'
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
                            'degree': 14
                        }
                    ],
                    'irrep': '2E5g',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/10'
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
                            'degree': 23
                        }
                    ],
                    'irrep': '1E1hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/11'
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
                            'degree': 23
                        }
                    ],
                    'irrep': '2E1hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/12'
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
                            'degree': 21
                        }
                    ],
                    'irrep': '1E3hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/13'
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
                            'degree': 21
                        }
                    ],
                    'irrep': '2E3hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/14'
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
                            'degree': 19
                        }
                    ],
                    'irrep': '1E5hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/15'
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
                            'degree': 19
                        }
                    ],
                    'irrep': '2E5hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/16'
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
                            'degree': 17
                        }
                    ],
                    'irrep': '1E7hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/17'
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
                            'degree': 17
                        }
                    ],
                    'irrep': '2E7hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/18'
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
                            'degree': 15
                        }
                    ],
                    'irrep': '1E9hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/19'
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
                            'degree': 15
                        }
                    ],
                    'irrep': '2E9hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/20'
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
                            'degree': 13
                        }
                    ],
                    'irrep': '1E11hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/21'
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
                            'degree': 13
                        }
                    ],
                    'irrep': '2E11hg',
                    'module': 'double/2C12h#/invariants/binary/semi_invariants/22'
                }
            ]
        },
        'molien': {'irreps': 'double/2C12h#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D12h-C12h#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D12h-C12h#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D12h-C12h.json.gz',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E9hg',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E9hg',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E11hg',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E11hg',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E9hu',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E9hu',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E11hu',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E11hu',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [4, 0, 5, 0, 1, 0, 0, 0, 0, 0, 3, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 3, 0, 3, 0, 0, 0, 0, 0, 1, 0, 5, 0, 4]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 7, 0, 3, 0, 0, 0, 0, 0, 1, 0, 5]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 5, 0, 1, 0, 0, 0, 0, 0, 3, 0, 7]}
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
            50,
            51,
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
            55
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
            'elements': [24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35],
            'sign': -1
        },
        {
            'class': 'C2pp',
            'elements': [36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47],
            'sign': -1
        },
        {'class': 'i', 'elements': [48], 'sign': 1},
        {'class': 'bi', 'elements': [49], 'sign': 1},
        {'class': 'sh', 'elements': [50, 51], 'sign': 1},
        {'class': 'S12', 'elements': [52, 54], 'sign': 1},
        {'class': 'bS12', 'elements': [53, 55], 'sign': 1},
        {'class': 'S6', 'elements': [56, 58], 'sign': 1},
        {'class': 'bS6', 'elements': [57, 59], 'sign': 1},
        {'class': 'S4', 'elements': [60, 62], 'sign': 1},
        {'class': 'bS4', 'elements': [61, 63], 'sign': 1},
        {'class': 'S3', 'elements': [64, 66], 'sign': 1},
        {'class': 'bS3', 'elements': [65, 67], 'sign': 1},
        {'class': 'S125', 'elements': [68, 70], 'sign': 1},
        {'class': 'bS125', 'elements': [69, 71], 'sign': 1},
        {
            'class': 'sv',
            'elements': [72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83],
            'sign': -1
        },
        {
            'class': 'sd',
            'elements': [84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95],
            'sign': -1
        }
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D12h#/spin_orbitals',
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
                    'corepresentation': '1E9hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E9hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E9hg',
            'terms': [
                {'corepresentation': '1E9hg', 'multiplicity': 1},
                {'corepresentation': '2E9hg', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E11hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E11hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E11hg',
            'terms': [
                {'corepresentation': '1E11hg', 'multiplicity': 1},
                {'corepresentation': '2E11hg', 'multiplicity': 1}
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
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E9hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E9hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E9hu',
            'terms': [
                {'corepresentation': '1E9hu', 'multiplicity': 1},
                {'corepresentation': '2E9hu', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E11hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E11hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E11hu',
            'terms': [
                {'corepresentation': '1E11hu', 'multiplicity': 1},
                {'corepresentation': '2E11hu', 'multiplicity': 1}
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
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 2},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 2},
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
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 2},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 2},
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 2},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 2},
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 2},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 2},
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 21}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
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
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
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
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '1E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 1},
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
                    'corepresentation': '2E9hg',
                    'dim': 1,
                    'from': {'irrep': 'E9hg', 'kappa': 2},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '1E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 2},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 1},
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
                    'corepresentation': '2E11hg',
                    'dim': 1,
                    'from': {'irrep': 'E11hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D12h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {
                '1E11hg': 0,
                '1E11hu': 0,
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 0,
                '1E3hu': 0,
                '1E5hg': 0,
                '1E5hu': 0,
                '1E7hg': 0,
                '1E7hu': 0,
                '1E9hg': 0,
                '1E9hu': 0,
                '2E11hg': 0,
                '2E11hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 0,
                '2E3hu': 0,
                '2E5hg': 0,
                '2E5hu': 0,
                '2E7hg': 0,
                '2E7hu': 0,
                '2E9hg': 0,
                '2E9hu': 0
            },
            {
                '1E11hg': 0,
                '1E11hu': 0,
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 0,
                '1E5hu': 0,
                '1E7hg': 0,
                '1E7hu': 0,
                '1E9hg': 0,
                '1E9hu': 0,
                '2E11hg': 0,
                '2E11hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 0,
                '2E5hu': 0,
                '2E7hg': 0,
                '2E7hu': 0,
                '2E9hg': 0,
                '2E9hu': 0
            },
            {
                '1E11hg': 0,
                '1E11hu': 0,
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 1,
                '1E5hu': 0,
                '1E7hg': 0,
                '1E7hu': 0,
                '1E9hg': 0,
                '1E9hu': 0,
                '2E11hg': 0,
                '2E11hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 1,
                '2E5hu': 0,
                '2E7hg': 0,
                '2E7hu': 0,
                '2E9hg': 0,
                '2E9hu': 0
            },
            {
                '1E11hg': 0,
                '1E11hu': 0,
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 1,
                '1E5hu': 0,
                '1E7hg': 1,
                '1E7hu': 0,
                '1E9hg': 0,
                '1E9hu': 0,
                '2E11hg': 0,
                '2E11hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 1,
                '2E5hu': 0,
                '2E7hg': 1,
                '2E7hu': 0,
                '2E9hg': 0,
                '2E9hu': 0
            },
            {
                '1E11hg': 0,
                '1E11hu': 0,
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 1,
                '1E5hu': 0,
                '1E7hg': 1,
                '1E7hu': 0,
                '1E9hg': 1,
                '1E9hu': 0,
                '2E11hg': 0,
                '2E11hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 1,
                '2E5hu': 0,
                '2E7hg': 1,
                '2E7hu': 0,
                '2E9hg': 1,
                '2E9hu': 0
            },
            {
                '1E11hg': 1,
                '1E11hu': 0,
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 1,
                '1E5hu': 0,
                '1E7hg': 1,
                '1E7hu': 0,
                '1E9hg': 1,
                '1E9hu': 0,
                '2E11hg': 1,
                '2E11hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 1,
                '2E5hu': 0,
                '2E7hg': 1,
                '2E7hu': 0,
                '2E9hg': 1,
                '2E9hu': 0
            },
            {
                '1E11hg': 2,
                '1E11hu': 0,
                '1E1hg': 1,
                '1E1hu': 0,
                '1E3hg': 1,
                '1E3hu': 0,
                '1E5hg': 1,
                '1E5hu': 0,
                '1E7hg': 1,
                '1E7hu': 0,
                '1E9hg': 1,
                '1E9hu': 0,
                '2E11hg': 2,
                '2E11hu': 0,
                '2E1hg': 1,
                '2E1hu': 0,
                '2E3hg': 1,
                '2E3hu': 0,
                '2E5hg': 1,
                '2E5hu': 0,
                '2E7hg': 1,
                '2E7hu': 0,
                '2E9hg': 1,
                '2E9hu': 0
            }
        ],
        'twoJ_max': 13,
        'u': [
            {
                '1E11hg': 0,
                '1E11hu': 0,
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 0,
                '1E5hg': 0,
                '1E5hu': 0,
                '1E7hg': 0,
                '1E7hu': 0,
                '1E9hg': 0,
                '1E9hu': 0,
                '2E11hg': 0,
                '2E11hu': 0,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 0,
                '2E5hg': 0,
                '2E5hu': 0,
                '2E7hg': 0,
                '2E7hu': 0,
                '2E9hg': 0,
                '2E9hu': 0
            },
            {
                '1E11hg': 0,
                '1E11hu': 0,
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 0,
                '1E7hg': 0,
                '1E7hu': 0,
                '1E9hg': 0,
                '1E9hu': 0,
                '2E11hg': 0,
                '2E11hu': 0,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 0,
                '2E7hg': 0,
                '2E7hu': 0,
                '2E9hg': 0,
                '2E9hu': 0
            },
            {
                '1E11hg': 0,
                '1E11hu': 0,
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 1,
                '1E7hg': 0,
                '1E7hu': 0,
                '1E9hg': 0,
                '1E9hu': 0,
                '2E11hg': 0,
                '2E11hu': 0,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 1,
                '2E7hg': 0,
                '2E7hu': 0,
                '2E9hg': 0,
                '2E9hu': 0
            },
            {
                '1E11hg': 0,
                '1E11hu': 0,
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 1,
                '1E7hg': 0,
                '1E7hu': 1,
                '1E9hg': 0,
                '1E9hu': 0,
                '2E11hg': 0,
                '2E11hu': 0,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 1,
                '2E7hg': 0,
                '2E7hu': 1,
                '2E9hg': 0,
                '2E9hu': 0
            },
            {
                '1E11hg': 0,
                '1E11hu': 0,
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 1,
                '1E7hg': 0,
                '1E7hu': 1,
                '1E9hg': 0,
                '1E9hu': 1,
                '2E11hg': 0,
                '2E11hu': 0,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 1,
                '2E7hg': 0,
                '2E7hu': 1,
                '2E9hg': 0,
                '2E9hu': 1
            },
            {
                '1E11hg': 0,
                '1E11hu': 1,
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 1,
                '1E7hg': 0,
                '1E7hu': 1,
                '1E9hg': 0,
                '1E9hu': 1,
                '2E11hg': 0,
                '2E11hu': 1,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 1,
                '2E7hg': 0,
                '2E7hu': 1,
                '2E9hg': 0,
                '2E9hu': 1
            },
            {
                '1E11hg': 0,
                '1E11hu': 2,
                '1E1hg': 0,
                '1E1hu': 1,
                '1E3hg': 0,
                '1E3hu': 1,
                '1E5hg': 0,
                '1E5hu': 1,
                '1E7hg': 0,
                '1E7hu': 1,
                '1E9hg': 0,
                '1E9hu': 1,
                '2E11hg': 0,
                '2E11hu': 2,
                '2E1hg': 0,
                '2E1hu': 1,
                '2E3hg': 0,
                '2E3hu': 1,
                '2E5hg': 0,
                '2E5hu': 1,
                '2E7hg': 0,
                '2E7hu': 1,
                '2E9hg': 0,
                '2E9hu': 1
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D12h-C12h#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n75',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n75',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n75',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n75',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n34',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n34',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n36',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n36',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n75',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n75',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n75',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n75',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n34',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n34',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n36',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n36',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n75',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n75',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n34',
                'class_size': 6,
                'covers': ['n01', 'n02'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n52',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n36',
                'class_size': 6,
                'covers': ['n01', 'n03'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n54',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n75',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n75',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n75',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n34',
                'class_size': 6,
                'covers': ['n01', 'n06'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n52',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n36',
                'class_size': 6,
                'covers': ['n01', 'n07'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n54',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n34',
                'class_size': 12,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n16',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n34',
                'class_size': 12,
                'covers': ['n02', 'n05', 'n06'],
                'id': 'n17',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n36',
                'class_size': 12,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n18',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n36',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n36',
                'class_size': 12,
                'covers': ['n03', 'n05', 'n07'],
                'id': 'n19',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n36',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n01', 'n08'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n75',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n12',
                'class_size': 4,
                'covers': ['n02', 'n08'],
                'id': 'n21',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n63',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n12',
                'class_size': 4,
                'covers': ['n03', 'n08'],
                'id': 'n22',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n65',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n04', 'n08'],
                'id': 'n23',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n75',
                'order': 6,
                'record': 'double/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n05', 'n08'],
                'id': 'n24',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n75',
                'order': 6,
                'record': 'double/S6b#',
                'symbol': 'S_6b'
            },
            {
                'centralizer': 'n12',
                'class_size': 4,
                'covers': ['n06', 'n08'],
                'id': 'n25',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n63',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n12',
                'class_size': 4,
                'covers': ['n07', 'n08'],
                'id': 'n26',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n65',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n09'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n75',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n09', 'n10'],
                'id': 'n28',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n67',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n09', 'n11'],
                'id': 'n29',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n67',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n09', 'n12', 'n13'],
                'id': 'n30',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n75',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n09'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n75',
                'order': 8,
                'record': 'double/2S4#',
                'symbol': '2S_4'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n09', 'n14'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n67',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n09', 'n15'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n67',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n34',
                'class_size': 6,
                'covers': ['n10', 'n12', 'n14', 'n16', 'n17'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n52',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n12',
                'class_size': 6,
                'covers': ['n10', 'n13', 'n14'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n52',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n36',
                'class_size': 6,
                'covers': ['n11', 'n12', 'n15', 'n18', 'n19'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n54',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n12',
                'class_size': 6,
                'covers': ['n11', 'n13', 'n15'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n54',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n09', 'n20'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n75',
                'order': 12,
                'record': 'double/2C6#',
                'symbol': '2C_6'
            },
            {
                'centralizer': 'n12',
                'class_size': 2,
                'covers': ['n10', 'n20', 'n21'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n71',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n12',
                'class_size': 2,
                'covers': ['n11', 'n20', 'n22'],
                'id': 'n40',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n73',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n12', 'n20', 'n23', 'n24'],
                'id': 'n41',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n75',
                'order': 12,
                'record': 'double/2S6#',
                'symbol': '2S_6'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n13', 'n20'],
                'id': 'n42',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n75',
                'order': 12,
                'record': 'double/2C3h#',
                'symbol': '2C_3h'
            },
            {
                'centralizer': 'n12',
                'class_size': 2,
                'covers': ['n14', 'n20', 'n25'],
                'id': 'n43',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n71',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n12',
                'class_size': 2,
                'covers': ['n15', 'n20', 'n26'],
                'id': 'n44',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n73',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n12',
                'class_size': 4,
                'covers': ['n16', 'n21', 'n23', 'n25'],
                'id': 'n45',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n63',
                'order': 12,
                'record': 'magnetic-double/D3d-S6#',
                'symbol': 'D_3d(S_6)'
            },
            {
                'centralizer': 'n12',
                'class_size': 4,
                'covers': ['n17', 'n21', 'n24', 'n25'],
                'id': 'n46',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n63',
                'order': 12,
                'record': 'magnetic-double/D3d-S6b#',
                'symbol': 'D_3d(S_6)b'
            },
            {
                'centralizer': 'n12',
                'class_size': 4,
                'covers': ['n18', 'n22', 'n23', 'n26'],
                'id': 'n47',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n65',
                'order': 12,
                'record': 'magnetic-double/D3d-S6#',
                'symbol': 'D_3d(S_6)'
            },
            {
                'centralizer': 'n12',
                'class_size': 4,
                'covers': ['n19', 'n22', 'n24', 'n26'],
                'id': 'n48',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n65',
                'order': 12,
                'record': 'magnetic-double/D3d-S6b#',
                'symbol': 'D_3d(S_6)b'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n27', 'n28', 'n29'],
                'id': 'n49',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n67',
                'order': 16,
                'record': 'magnetic-double/2D4-C4#',
                'symbol': '2D_4(C_4)'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n27', 'n30', 'n31'],
                'id': 'n50',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n75',
                'order': 16,
                'record': 'double/2C4h#',
                'symbol': '2C_4h'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n27', 'n32', 'n33'],
                'id': 'n51',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n67',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n28', 'n30', 'n32', 'n34', 'n35'],
                'id': 'n52',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n67',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n28', 'n31', 'n33'],
                'id': 'n53',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': False,
                'normalizer': 'n67',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n29', 'n30', 'n33', 'n36', 'n37'],
                'id': 'n54',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n67',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n29', 'n31', 'n32'],
                'id': 'n55',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n67',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n27', 'n38'],
                'id': 'n56',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n75',
                'order': 24,
                'record': 'double/2C12#',
                'symbol': '2C_12'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n28', 'n38', 'n39'],
                'id': 'n57',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n75',
                'order': 24,
                'record': 'magnetic-double/2D6-C6#',
                'symbol': '2D_6(C_6)'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n29', 'n38', 'n40'],
                'id': 'n58',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n75',
                'order': 24,
                'record': 'magnetic-double/2D6-C6#',
                'symbol': '2D_6(C_6)'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n30', 'n38', 'n41', 'n42'],
                'id': 'n59',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n75',
                'order': 24,
                'record': 'double/2C6h#',
                'symbol': '2C_6h'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n31', 'n38'],
                'id': 'n60',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n38',
                'normal': True,
                'normalizer': 'n75',
                'order': 24,
                'record': 'double/2S12#',
                'symbol': '2S_12'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n32', 'n38', 'n43'],
                'id': 'n61',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n39',
                'normal': True,
                'normalizer': 'n75',
                'order': 24,
                'record': 'magnetic-double/2C6v-C6#',
                'symbol': '2C_6v(C_6)'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n33', 'n38', 'n44'],
                'id': 'n62',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': True,
                'normalizer': 'n75',
                'order': 24,
                'record': 'magnetic-double/2C6v-C6#',
                'symbol': '2C_6v(C_6)'
            },
            {
                'centralizer': 'n12',
                'class_size': 2,
                'covers': ['n34', 'n39', 'n41', 'n43', 'n45', 'n46'],
                'id': 'n63',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n71',
                'order': 24,
                'record': 'magnetic-double/2D3d-S6#',
                'symbol': '2D_3d(S_6)'
            },
            {
                'centralizer': 'n12',
                'class_size': 2,
                'covers': ['n35', 'n39', 'n42', 'n43'],
                'id': 'n64',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n42',
                'normal': False,
                'normalizer': 'n71',
                'order': 24,
                'record': 'magnetic-double/2D3h-C3h#',
                'symbol': '2D_3h(C_3h)'
            },
            {
                'centralizer': 'n12',
                'class_size': 2,
                'covers': ['n36', 'n40', 'n41', 'n44', 'n47', 'n48'],
                'id': 'n65',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n73',
                'order': 24,
                'record': 'magnetic-double/2D3d-S6#',
                'symbol': '2D_3d(S_6)'
            },
            {
                'centralizer': 'n12',
                'class_size': 2,
                'covers': ['n37', 'n40', 'n42', 'n44'],
                'id': 'n66',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n44',
                'normal': False,
                'normalizer': 'n73',
                'order': 24,
                'record': 'magnetic-double/2D3h-C3h#',
                'symbol': '2D_3h(C_3h)'
            },
            {
                'centralizer': 'n12',
                'class_size': 3,
                'covers': ['n49', 'n50', 'n51', 'n52', 'n53', 'n54', 'n55'],
                'id': 'n67',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n67',
                'order': 32,
                'record': 'magnetic-double/2D4h-C4h#',
                'symbol': '2D_4h(C_4h)'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n49', 'n56', 'n57', 'n58'],
                'id': 'n68',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': True,
                'normalizer': 'n75',
                'order': 48,
                'record': 'magnetic-double/2D12-C12#',
                'symbol': '2D_12(C_12)'
            },
            {
                'centralizer': 'n69',
                'class_size': 1,
                'covers': ['n50', 'n56', 'n59', 'n60'],
                'id': 'n69',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n47',
                'normal': True,
                'normalizer': 'n75',
                'order': 48,
                'record': 'double/2C12h#',
                'symbol': '2C_12h'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n51', 'n56', 'n61', 'n62'],
                'id': 'n70',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n48',
                'normal': True,
                'normalizer': 'n75',
                'order': 48,
                'record': 'magnetic-double/2C12v-C12#',
                'symbol': '2C_12v(C_12)'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n52', 'n57', 'n59', 'n61', 'n63', 'n64'],
                'id': 'n71',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': True,
                'normalizer': 'n75',
                'order': 48,
                'record': 'magnetic-double/2D6h-C6h#',
                'symbol': '2D_6h(C_6h)'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n53', 'n57', 'n60', 'n62'],
                'id': 'n72',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n50',
                'normal': True,
                'normalizer': 'n75',
                'order': 48,
                'record': 'magnetic-double/2D6d-S12#',
                'symbol': '2D_6d(S_12)'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n54', 'n58', 'n59', 'n62', 'n65', 'n66'],
                'id': 'n73',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n51',
                'normal': True,
                'normalizer': 'n75',
                'order': 48,
                'record': 'magnetic-double/2D6h-C6h#',
                'symbol': '2D_6h(C_6h)'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n55', 'n58', 'n60', 'n61'],
                'id': 'n74',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n52',
                'normal': True,
                'normalizer': 'n75',
                'order': 48,
                'record': 'magnetic-double/2D6d-S12#',
                'symbol': '2D_6d(S_12)'
            },
            {
                'centralizer': 'n12',
                'class_size': 1,
                'covers': ['n67', 'n68', 'n69', 'n70', 'n71', 'n72', 'n73', 'n74'],
                'id': 'n75',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n75',
                'order': 96,
                'record': 'magnetic-double/2D12h-C12h#',
                'symbol': '2D_12h(C_12h)'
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
            'symmetrized_cube': [{'corepresentation': '1E9hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3hg',
            'symmetrized_cube': [{'corepresentation': '2E9hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E5hg',
            'symmetrized_cube': [{'corepresentation': '2E9hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E5g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E5hg',
            'symmetrized_cube': [{'corepresentation': '1E9hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E5g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E7hg',
            'symmetrized_cube': [{'corepresentation': '2E3hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E5g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E7hg',
            'symmetrized_cube': [{'corepresentation': '1E3hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E5g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E9hg',
            'symmetrized_cube': [{'corepresentation': '1E3hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E9hg',
            'symmetrized_cube': [{'corepresentation': '2E3hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E11hg',
            'symmetrized_cube': [{'corepresentation': '1E9hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E11hg',
            'symmetrized_cube': [{'corepresentation': '2E9hg', 'multiplicity': 1}],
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
            'symmetrized_cube': [{'corepresentation': '1E9hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3hu',
            'symmetrized_cube': [{'corepresentation': '2E9hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E5hu',
            'symmetrized_cube': [{'corepresentation': '2E9hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E5g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E5hu',
            'symmetrized_cube': [{'corepresentation': '1E9hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E5g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E7hu',
            'symmetrized_cube': [{'corepresentation': '2E3hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E5g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E7hu',
            'symmetrized_cube': [{'corepresentation': '1E3hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E5g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E9hu',
            'symmetrized_cube': [{'corepresentation': '1E3hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E9hu',
            'symmetrized_cube': [{'corepresentation': '2E3hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E3g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E11hu',
            'symmetrized_cube': [{'corepresentation': '1E9hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E11hu',
            'symmetrized_cube': [{'corepresentation': '2E9hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1g', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C12h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D12h-C12h#/corepresentations',
    'vector_products': 'magnetic/D12h-C12h#/fusion',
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': '1E9hg',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': '2E9hg',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': '1E11hg',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': '2E11hg',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': '1E9hu',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': '2E9hu',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': '1E11hu',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': '2E11hu',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                    'denominator': [2, 2, 12],
                    'numerator': [2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'denominator': [2, 2, 12],
                    'numerator': [4, 3, 5, 3, 1, 0, 0, 0, 0, 1, 3, 5, 3, 4]
                },
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [4, 3, 2, 1, 0, 0, 0, 0, 0, 1, 2, 3]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [4, 0, 5, 0, 1, 0, 0, 0, 0, 0, 3, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [4, 0, 5, 0, 1, 0, 0, 0, 0, 0, 3, 0, 3]}
            }
        }
    ]
}
