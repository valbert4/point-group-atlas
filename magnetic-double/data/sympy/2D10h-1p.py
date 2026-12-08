# 2D10h-1p (2D_10h1'): data/json/2D10h-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'E',
            'element_order': 4,
            'inverse_class': 'bE',
            'power_map': 'bE'
        },
        {
            'ambivalent': False,
            'class': 'bE',
            'element_order': 4,
            'inverse_class': 'E',
            'power_map': 'bE'
        },
        {
            'ambivalent': False,
            'class': 'C10',
            'element_order': 10,
            'inverse_class': 'bC10',
            'power_map': 'bC5'
        },
        {
            'ambivalent': False,
            'class': 'bC10',
            'element_order': 10,
            'inverse_class': 'C10',
            'power_map': 'bC5'
        },
        {
            'ambivalent': False,
            'class': 'C5',
            'element_order': 20,
            'inverse_class': 'bC5',
            'power_map': 'bC52'
        },
        {
            'ambivalent': False,
            'class': 'bC5',
            'element_order': 20,
            'inverse_class': 'C5',
            'power_map': 'bC52'
        },
        {
            'ambivalent': False,
            'class': 'C103',
            'element_order': 10,
            'inverse_class': 'bC103',
            'power_map': 'C52'
        },
        {
            'ambivalent': False,
            'class': 'bC103',
            'element_order': 10,
            'inverse_class': 'C103',
            'power_map': 'C52'
        },
        {
            'ambivalent': False,
            'class': 'C52',
            'element_order': 20,
            'inverse_class': 'bC52',
            'power_map': 'C5'
        },
        {
            'ambivalent': False,
            'class': 'bC52',
            'element_order': 20,
            'inverse_class': 'C52',
            'power_map': 'C5'
        },
        {
            'ambivalent': True,
            'class': 'C2',
            'element_order': 2,
            'inverse_class': 'C2',
            'power_map': 'E'
        },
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
            'ambivalent': False,
            'class': 'i',
            'element_order': 4,
            'inverse_class': 'bi',
            'power_map': 'bE'
        },
        {
            'ambivalent': False,
            'class': 'bi',
            'element_order': 4,
            'inverse_class': 'i',
            'power_map': 'bE'
        },
        {
            'ambivalent': True,
            'class': 'sh',
            'element_order': 2,
            'inverse_class': 'sh',
            'power_map': 'E'
        },
        {
            'ambivalent': False,
            'class': 'S10',
            'element_order': 20,
            'inverse_class': 'bS10',
            'power_map': 'C5'
        },
        {
            'ambivalent': False,
            'class': 'bS10',
            'element_order': 20,
            'inverse_class': 'S10',
            'power_map': 'C5'
        },
        {
            'ambivalent': False,
            'class': 'S5',
            'element_order': 10,
            'inverse_class': 'bS5',
            'power_map': 'C52'
        },
        {
            'ambivalent': False,
            'class': 'bS5',
            'element_order': 10,
            'inverse_class': 'S5',
            'power_map': 'C52'
        },
        {
            'ambivalent': False,
            'class': 'S103',
            'element_order': 20,
            'inverse_class': 'bS103',
            'power_map': 'bC52'
        },
        {
            'ambivalent': False,
            'class': 'bS103',
            'element_order': 20,
            'inverse_class': 'S103',
            'power_map': 'bC52'
        },
        {
            'ambivalent': False,
            'class': 'S53',
            'element_order': 10,
            'inverse_class': 'bS53',
            'power_map': 'bC5'
        },
        {
            'ambivalent': False,
            'class': 'bS53',
            'element_order': 10,
            'inverse_class': 'S53',
            'power_map': 'bC5'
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
            'A1g',
            'A2g',
            'B1g',
            'B2g',
            'E1g',
            'E2g',
            'E3g',
            'E4g',
            'A1u',
            'A2u',
            'B1u',
            'B2u',
            'E1u',
            'E2u',
            'E3u',
            'E4u',
            'E1hg',
            'E3hg',
            'E5hg',
            'E7hg',
            'E9hg',
            'E1hu',
            'E3hu',
            'E5hu',
            'E7hu',
            'E9hu'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'A1g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/40/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/41/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/42/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/43/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/44/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/45/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/46/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/47/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/48/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/49/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/50/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/52/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/53/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/54/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/55/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/56/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/57/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/59/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/60/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/61/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/62/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/63/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/64/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/65/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/66/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/67/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/68/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/69/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/70/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/71/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/72/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/73/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/74/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/75/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/76/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/77/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/78/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/79/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/120/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/121/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/122/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/123/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/124/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/125/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/126/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/127/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/128/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/129/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/130/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/131/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/132/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/133/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/134/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/135/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/136/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/137/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/138/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/139/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/140/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/141/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/142/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/143/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/144/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/145/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/146/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/147/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/148/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/149/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/150/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/151/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/152/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/153/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/154/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/155/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/156/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/157/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/158/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/159/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/160/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/160/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/161/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/162/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/163/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/164/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/164/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/165/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/165/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/166/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/167/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/167/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/168/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/168/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/169/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/169/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/170/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/170/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/171/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/172/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/172/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/173/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/174/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/175/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/175/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/175/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/176/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/177/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/177/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/178/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/179/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/179/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/179/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/179/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/180/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/180/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/181/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/181/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/182/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/183/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/183/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/184/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/184/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/184/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/184/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/185/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/185/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/186/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/186/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/187/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/187/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/187/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/188/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/188/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/189/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/189/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/190/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/190/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/190/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/191/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/191/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/192/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/192/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/192/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/193/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/193/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/194/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/194/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/194/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/195/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/195/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/196/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/196/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/197/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/198/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/199/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/199/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/200/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/200/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/201/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/202/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/203/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/204/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/204/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/205/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/205/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/206/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/207/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/207/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/208/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/209/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/209/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/209/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/210/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/211/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hu',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/212/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/212/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hu',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/213/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hu',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/214/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D10h#/clebsch_gordan/products/214/couplings/2',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,20)) + Rational(-1,1)*exp(2*pi*I*Rational(3,20)) + Rational(1,1)*exp(2*pi*I*Rational(5,20)) + Rational(-1,1)*exp(2*pi*I*Rational(7,20))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,20)) + Rational(1,1)*exp(2*pi*I*Rational(3,20)) + Rational(-1,1)*exp(2*pi*I*Rational(5,20)) + Rational(1,1)*exp(2*pi*I*Rational(7,20))),
                Rational(0,1),
                Rational(0,1)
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
            ['C2p'],
            ['C2pp'],
            ['i'],
            ['bi'],
            ['sh'],
            ['S10'],
            ['bS10'],
            ['S5'],
            ['bS5'],
            ['S103'],
            ['bS103'],
            ['S53'],
            ['bS53'],
            ['sv'],
            ['sd']
        ],
        'rows': [
            ['E1hg'],
            ['E3hg'],
            ['E5hg'],
            ['E7hg'],
            ['E9hg'],
            ['E1hu'],
            ['E3hu'],
            ['E5hu'],
            ['E7hu'],
            ['E9hu']
        ]
    },
    'corepresentations': [
        {
            'N': 'double/2D10h#/clebsch_gordan/products/160/couplings/0',
            'case': 'a',
            'irrep': 'E1hg'
        },
        {
            'N': 'double/2D10h#/clebsch_gordan/products/170/couplings/0',
            'case': 'a',
            'irrep': 'E3hg'
        },
        {
            'N': 'double/2D10h#/clebsch_gordan/products/179/couplings/0',
            'case': 'a',
            'irrep': 'E5hg'
        },
        {
            'N': 'double/2D10h#/clebsch_gordan/products/187/couplings/0',
            'case': 'a',
            'irrep': 'E7hg'
        },
        {
            'N': 'double/2D10h#/clebsch_gordan/products/194/couplings/0',
            'case': 'a',
            'irrep': 'E9hg'
        },
        {
            'N': 'double/2D10h#/clebsch_gordan/products/200/couplings/0',
            'case': 'a',
            'irrep': 'E1hu'
        },
        {
            'N': 'double/2D10h#/clebsch_gordan/products/205/couplings/0',
            'case': 'a',
            'irrep': 'E3hu'
        },
        {
            'N': 'double/2D10h#/clebsch_gordan/products/209/couplings/0',
            'case': 'a',
            'irrep': 'E5hu'
        },
        {
            'N': 'double/2D10h#/clebsch_gordan/products/212/couplings/0',
            'case': 'a',
            'irrep': 'E7hu'
        },
        {
            'N': 'double/2D10h#/clebsch_gordan/products/214/couplings/0',
            'case': 'a',
            'irrep': 'E9hu'
        }
    ],
    'fusion': {
        'corepresentations': [
            'A1g',
            'A2g',
            'B1g',
            'B2g',
            'E1g',
            'E2g',
            'E3g',
            'E4g',
            'A1u',
            'A2u',
            'B1u',
            'B2u',
            'E1u',
            'E2u',
            'E3u',
            'E4u',
            'E1hg',
            'E3hg',
            'E5hg',
            'E7hg',
            'E9hg',
            'E1hu',
            'E3hu',
            'E5hu',
            'E7hu',
            'E9hu'
        ],
        'products': [
            {
                'a': 'A1g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'E1g',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E7hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E7hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E7hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E7hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'A1u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'E1u',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E7hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E7hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E7hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E7hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E3g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E1u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E3u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E3g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E3u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E3u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E3u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E1u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E3g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E3g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hu',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hu',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hu',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D10h#',
        'abstract_type': 'Z_2 x ((Z_20 x Z_2) : Z_2)',
        'centralizer': {'normalizer_index': 40, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D10h-1p#',
        'gap_smallgroup_id': [160, 216],
        'hermann_mauguin': "^d10/mmm1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "2D_20h1'"},
        'symbol': "2D_10h1'",
        'symmetry_number': 'rotation/D10h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 20},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 22}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 44,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [11, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2D10h#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 2
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 20
                        }
                    ],
                    'irrep': 'A2g',
                    'module': 'double/2D10h#/invariants/binary/semi_invariants/0'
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
                            'degree': 12
                        }
                    ],
                    'irrep': 'B1g',
                    'module': 'double/2D10h#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 10},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 12}
                    ],
                    'irrep': 'B2g',
                    'module': 'double/2D10h#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': 'double/2D10h#/invariants/molien',
        'two_vectors': 'magnetic/D10h-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D10h-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D10h-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1hg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'E1g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E3hg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'E3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5hg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E7hg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'E3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E9hg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'E1g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1hu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'E1g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E3hu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'E3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5hu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E7hu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'E3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E9hu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'E1g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'E1g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 2},
                        {'corepresentation': 'E1g', 'multiplicity': 1},
                        {'corepresentation': 'E2g', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 2},
                        {'corepresentation': 'E1g', 'multiplicity': 2},
                        {'corepresentation': 'E2g', 'multiplicity': 1},
                        {'corepresentation': 'E3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 4, 0, 4]},
                    'electric-toroidal': {'count': [0, 1, 0, 2, 0]},
                    'magnetic': {'count': [0, 4, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 4, 0, 2, 0, 0, 0, 1, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 3, 0, 1, 0, 0, 0, 2, 0, 4]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2D10h#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {
                'E1hg': 1,
                'E1hu': 0,
                'E3hg': 0,
                'E3hu': 0,
                'E5hg': 0,
                'E5hu': 0,
                'E7hg': 0,
                'E7hu': 0,
                'E9hg': 0,
                'E9hu': 0
            },
            {
                'E1hg': 1,
                'E1hu': 0,
                'E3hg': 1,
                'E3hu': 0,
                'E5hg': 0,
                'E5hu': 0,
                'E7hg': 0,
                'E7hu': 0,
                'E9hg': 0,
                'E9hu': 0
            },
            {
                'E1hg': 1,
                'E1hu': 0,
                'E3hg': 1,
                'E3hu': 0,
                'E5hg': 1,
                'E5hu': 0,
                'E7hg': 0,
                'E7hu': 0,
                'E9hg': 0,
                'E9hu': 0
            },
            {
                'E1hg': 1,
                'E1hu': 0,
                'E3hg': 1,
                'E3hu': 0,
                'E5hg': 1,
                'E5hu': 0,
                'E7hg': 1,
                'E7hu': 0,
                'E9hg': 0,
                'E9hu': 0
            },
            {
                'E1hg': 1,
                'E1hu': 0,
                'E3hg': 1,
                'E3hu': 0,
                'E5hg': 1,
                'E5hu': 0,
                'E7hg': 1,
                'E7hu': 0,
                'E9hg': 1,
                'E9hu': 0
            },
            {
                'E1hg': 1,
                'E1hu': 0,
                'E3hg': 1,
                'E3hu': 0,
                'E5hg': 1,
                'E5hu': 0,
                'E7hg': 1,
                'E7hu': 0,
                'E9hg': 2,
                'E9hu': 0
            },
            {
                'E1hg': 1,
                'E1hu': 0,
                'E3hg': 1,
                'E3hu': 0,
                'E5hg': 1,
                'E5hu': 0,
                'E7hg': 2,
                'E7hu': 0,
                'E9hg': 2,
                'E9hu': 0
            }
        ],
        'twoJ_max': 13,
        'u': [
            {
                'E1hg': 0,
                'E1hu': 1,
                'E3hg': 0,
                'E3hu': 0,
                'E5hg': 0,
                'E5hu': 0,
                'E7hg': 0,
                'E7hu': 0,
                'E9hg': 0,
                'E9hu': 0
            },
            {
                'E1hg': 0,
                'E1hu': 1,
                'E3hg': 0,
                'E3hu': 1,
                'E5hg': 0,
                'E5hu': 0,
                'E7hg': 0,
                'E7hu': 0,
                'E9hg': 0,
                'E9hu': 0
            },
            {
                'E1hg': 0,
                'E1hu': 1,
                'E3hg': 0,
                'E3hu': 1,
                'E5hg': 0,
                'E5hu': 1,
                'E7hg': 0,
                'E7hu': 0,
                'E9hg': 0,
                'E9hu': 0
            },
            {
                'E1hg': 0,
                'E1hu': 1,
                'E3hg': 0,
                'E3hu': 1,
                'E5hg': 0,
                'E5hu': 1,
                'E7hg': 0,
                'E7hu': 1,
                'E9hg': 0,
                'E9hu': 0
            },
            {
                'E1hg': 0,
                'E1hu': 1,
                'E3hg': 0,
                'E3hu': 1,
                'E5hg': 0,
                'E5hu': 1,
                'E7hg': 0,
                'E7hu': 1,
                'E9hg': 0,
                'E9hu': 1
            },
            {
                'E1hg': 0,
                'E1hu': 1,
                'E3hg': 0,
                'E3hu': 1,
                'E5hg': 0,
                'E5hu': 1,
                'E7hg': 0,
                'E7hu': 1,
                'E9hg': 0,
                'E9hu': 2
            },
            {
                'E1hg': 0,
                'E1hu': 1,
                'E3hg': 0,
                'E3hu': 1,
                'E5hg': 0,
                'E5hu': 1,
                'E7hg': 0,
                'E7hu': 2,
                'E9hg': 0,
                'E9hu': 2
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D10h-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n163',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n163',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n163',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n163',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n163',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n163',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n163',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n163',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n150',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n150',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n80',
                'class_size': 10,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n80',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n82',
                'class_size': 10,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n82',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n150',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n150',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n82',
                'class_size': 10,
                'covers': ['n00'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n82',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n80',
                'class_size': 10,
                'covers': ['n00'],
                'id': 'n09',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n80',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n163',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n01'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n112',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n01'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n112',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n163',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n163',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n163',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n01'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n112',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n01'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n112',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n163',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n163',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n01', 'n04'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n163',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n01', 'n05'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n112',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n01', 'n06'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n112',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n163',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n163',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n01', 'n07'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n163',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n01', 'n08'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n112',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n01', 'n09'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n112',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n150',
                'class_size': 2,
                'covers': ['n02', 'n04', 'n07'],
                'id': 'n25',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': False,
                'normalizer': 'n150',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n150',
                'class_size': 2,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n26',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': False,
                'normalizer': 'n150',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n80',
                'class_size': 10,
                'covers': ['n02', 'n05', 'n09'],
                'id': 'n27',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n80',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n80',
                'class_size': 10,
                'covers': ['n03', 'n05', 'n09'],
                'id': 'n28',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n80',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n82',
                'class_size': 10,
                'covers': ['n02', 'n06', 'n08'],
                'id': 'n29',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n82',
                'class_size': 10,
                'covers': ['n03', 'n06', 'n08'],
                'id': 'n30',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n31',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n51',
                'normal': True,
                'normalizer': 'n163',
                'order': 5,
                'record': 'double/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n10', 'n11', 'n12'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n10', 'n13', 'n14'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': True,
                'normalizer': 'n163',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n10', 'n15', 'n16'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n11', 'n13', 'n16'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n11', 'n14', 'n15'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n12', 'n13', 'n15'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n12', 'n14', 'n16'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n10', 'n17', 'n18'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n163',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n11', 'n17', 'n19'],
                'id': 'n40',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n12', 'n17', 'n20'],
                'id': 'n41',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n163',
                'class_size': 1,
                'covers': ['n13', 'n17', 'n21'],
                'id': 'n42',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n163',
                'order': 8,
                'record': 'magnetic-double/2S2-1p#',
                'symbol': "2S_21'"
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n14', 'n17', 'n22'],
                'id': 'n43',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n27',
                'normal': True,
                'normalizer': 'n163',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n15', 'n17', 'n23'],
                'id': 'n44',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n16', 'n17', 'n24'],
                'id': 'n45',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n10', 'n19', 'n20'],
                'id': 'n46',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n11', 'n18', 'n20'],
                'id': 'n47',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n12', 'n18', 'n19'],
                'id': 'n48',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n10', 'n21', 'n22'],
                'id': 'n49',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': True,
                'normalizer': 'n163',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n13', 'n18', 'n22', 'n25', 'n26'],
                'id': 'n50',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n163',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n14', 'n18', 'n21'],
                'id': 'n51',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n163',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n10', 'n23', 'n24'],
                'id': 'n52',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n15', 'n18', 'n24'],
                'id': 'n53',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n16', 'n18', 'n23'],
                'id': 'n54',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n38',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n11', 'n21', 'n24'],
                'id': 'n55',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n39',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n13', 'n19', 'n24', 'n27', 'n28'],
                'id': 'n56',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n16', 'n19', 'n21'],
                'id': 'n57',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n11', 'n22', 'n23'],
                'id': 'n58',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n42',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n14', 'n19', 'n23'],
                'id': 'n59',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n15', 'n19', 'n22'],
                'id': 'n60',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n44',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n12', 'n21', 'n23'],
                'id': 'n61',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n13', 'n20', 'n23', 'n29', 'n30'],
                'id': 'n62',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n15', 'n20', 'n21'],
                'id': 'n63',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n47',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n12', 'n22', 'n24'],
                'id': 'n64',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n48',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n14', 'n20', 'n24'],
                'id': 'n65',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n16', 'n20', 'n22'],
                'id': 'n66',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n50',
                'normal': False,
                'normalizer': 'n112',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n01', 'n31'],
                'id': 'n67',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n51',
                'normal': True,
                'normalizer': 'n163',
                'order': 10,
                'record': 'double/2C5#',
                'symbol': '2C_5'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n02', 'n31'],
                'id': 'n68',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n70',
                'normal': True,
                'normalizer': 'n163',
                'order': 10,
                'record': 'double/S10#',
                'symbol': 'S_10'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n03', 'n31'],
                'id': 'n69',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n70',
                'normal': True,
                'normalizer': 'n163',
                'order': 10,
                'record': 'double/S10b#',
                'symbol': 'S_10b'
            },
            {
                'centralizer': 'n150',
                'class_size': 2,
                'covers': ['n04', 'n31'],
                'id': 'n70',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n75',
                'normal': False,
                'normalizer': 'n150',
                'order': 10,
                'record': 'magnetic-double/C10-C5#',
                'symbol': 'C_10(C_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 2,
                'covers': ['n05', 'n31'],
                'id': 'n71',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n76',
                'normal': False,
                'normalizer': 'n152',
                'order': 10,
                'record': 'magnetic-double/D5-C5#',
                'symbol': 'D_5(C_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 2,
                'covers': ['n06', 'n31'],
                'id': 'n72',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n77',
                'normal': False,
                'normalizer': 'n154',
                'order': 10,
                'record': 'magnetic-double/D5-C5#',
                'symbol': 'D_5(C_5)'
            },
            {
                'centralizer': 'n150',
                'class_size': 2,
                'covers': ['n07', 'n31'],
                'id': 'n73',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n79',
                'normal': False,
                'normalizer': 'n150',
                'order': 10,
                'record': 'magnetic-double/C5h-C5#',
                'symbol': 'C_5h(C_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 2,
                'covers': ['n08', 'n31'],
                'id': 'n74',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n80',
                'normal': False,
                'normalizer': 'n154',
                'order': 10,
                'record': 'magnetic-double/C5v-C5#',
                'symbol': 'C_5v(C_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 2,
                'covers': ['n09', 'n31'],
                'id': 'n75',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n81',
                'normal': False,
                'normalizer': 'n152',
                'order': 10,
                'record': 'magnetic-double/C5v-C5#',
                'symbol': 'C_5v(C_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n32', 'n33', 'n34', 'n35', 'n36', 'n37', 'n38'],
                'id': 'n76',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n52',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'double/2D2h#',
                'symbol': '2D_2h'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n32', 'n39', 'n40', 'n41', 'n46', 'n47', 'n48'],
                'id': 'n77',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n53',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2D2-1p#',
                'symbol': "2D_21'"
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n33', 'n39', 'n42', 'n43', 'n49', 'n50', 'n51'],
                'id': 'n78',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n54',
                'normal': True,
                'normalizer': 'n163',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n34', 'n39', 'n44', 'n45', 'n52', 'n53', 'n54'],
                'id': 'n79',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n55',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n80',
                'class_size': 5,
                'covers': ['n35', 'n40', 'n42', 'n45', 'n55', 'n56', 'n57'],
                'id': 'n80',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n56',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n36', 'n40', 'n43', 'n44', 'n58', 'n59', 'n60'],
                'id': 'n81',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n57',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n37', 'n41', 'n42', 'n44', 'n61', 'n62', 'n63'],
                'id': 'n82',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n58',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n38', 'n41', 'n43', 'n45', 'n64', 'n65', 'n66'],
                'id': 'n83',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n59',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n32', 'n49', 'n52', 'n55', 'n58', 'n61', 'n64'],
                'id': 'n84',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n60',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2D2h-D2#',
                'symbol': '2D_2h(D_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n33', 'n46', 'n52', 'n56', 'n59', 'n62', 'n65'],
                'id': 'n85',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n61',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n34', 'n46', 'n49', 'n57', 'n60', 'n63', 'n66'],
                'id': 'n86',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n62',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n35', 'n47', 'n50', 'n54', 'n58', 'n62', 'n66'],
                'id': 'n87',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n63',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n36', 'n47', 'n51', 'n53', 'n55', 'n63', 'n65'],
                'id': 'n88',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n64',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n37', 'n48', 'n50', 'n53', 'n56', 'n60', 'n64'],
                'id': 'n89',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n65',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n38', 'n48', 'n51', 'n54', 'n57', 'n59', 'n61'],
                'id': 'n90',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n66',
                'normal': False,
                'normalizer': 'n112',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n10', 'n67'],
                'id': 'n91',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n67',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'double/2C10#',
                'symbol': '2C_10'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n11', 'n67'],
                'id': 'n92',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n68',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'double/2D5#',
                'symbol': '2D_5'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n12', 'n67'],
                'id': 'n93',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n69',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'double/2D5#',
                'symbol': '2D_5'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n13', 'n67', 'n68', 'n69'],
                'id': 'n94',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n70',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'double/2S10#',
                'symbol': '2S_10'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n14', 'n67'],
                'id': 'n95',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n71',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'double/2C5h#',
                'symbol': '2C_5h'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n15', 'n67'],
                'id': 'n96',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n72',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'double/2C5v#',
                'symbol': '2C_5v'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n16', 'n67'],
                'id': 'n97',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n73',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'double/2C5v#',
                'symbol': '2C_5v'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n17', 'n67'],
                'id': 'n98',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n74',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'magnetic-double/2C5-1p#',
                'symbol': "2C_51'"
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n18', 'n67', 'n70'],
                'id': 'n99',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n75',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'magnetic-double/2C10-C5#',
                'symbol': '2C_10(C_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n19', 'n67', 'n71'],
                'id': 'n100',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n76',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'magnetic-double/2D5-C5#',
                'symbol': '2D_5(C_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n20', 'n67', 'n72'],
                'id': 'n101',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n77',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'magnetic-double/2D5-C5#',
                'symbol': '2D_5(C_5)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n21', 'n67'],
                'id': 'n102',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n78',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'magnetic-double/2S10-C5#',
                'symbol': '2S_10(C_5)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n22', 'n67', 'n73'],
                'id': 'n103',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n79',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'magnetic-double/2C5h-C5#',
                'symbol': '2C_5h(C_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n23', 'n67', 'n74'],
                'id': 'n104',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n80',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'magnetic-double/2C5v-C5#',
                'symbol': '2C_5v(C_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n24', 'n67', 'n75'],
                'id': 'n105',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n81',
                'normal': True,
                'normalizer': 'n163',
                'order': 20,
                'record': 'magnetic-double/2C5v-C5#',
                'symbol': '2C_5v(C_5)'
            },
            {
                'centralizer': 'n150',
                'class_size': 2,
                'covers': ['n25', 'n68', 'n70', 'n73'],
                'id': 'n106',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n101',
                'normal': False,
                'normalizer': 'n150',
                'order': 20,
                'record': 'magnetic-double/C10h-S10#',
                'symbol': 'C_10h(S_10)'
            },
            {
                'centralizer': 'n150',
                'class_size': 2,
                'covers': ['n26', 'n69', 'n70', 'n73'],
                'id': 'n107',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n101',
                'normal': False,
                'normalizer': 'n150',
                'order': 20,
                'record': 'magnetic-double/C10h-S10b#',
                'symbol': 'C_10h(S_10)b'
            },
            {
                'centralizer': 'n42',
                'class_size': 2,
                'covers': ['n27', 'n68', 'n71', 'n75'],
                'id': 'n108',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n107',
                'normal': False,
                'normalizer': 'n152',
                'order': 20,
                'record': 'magnetic-double/D5d-S10#',
                'symbol': 'D_5d(S_10)'
            },
            {
                'centralizer': 'n42',
                'class_size': 2,
                'covers': ['n28', 'n69', 'n71', 'n75'],
                'id': 'n109',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n107',
                'normal': False,
                'normalizer': 'n152',
                'order': 20,
                'record': 'magnetic-double/D5d-S10b#',
                'symbol': 'D_5d(S_10)b'
            },
            {
                'centralizer': 'n42',
                'class_size': 2,
                'covers': ['n29', 'n68', 'n72', 'n74'],
                'id': 'n110',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n113',
                'normal': False,
                'normalizer': 'n154',
                'order': 20,
                'record': 'magnetic-double/D5d-S10#',
                'symbol': 'D_5d(S_10)'
            },
            {
                'centralizer': 'n42',
                'class_size': 2,
                'covers': ['n30', 'n69', 'n72', 'n74'],
                'id': 'n111',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n113',
                'normal': False,
                'normalizer': 'n154',
                'order': 20,
                'record': 'magnetic-double/D5d-S10b#',
                'symbol': 'D_5d(S_10)b'
            },
            {
                'centralizer': 'n42',
                'class_size': 5,
                'covers': ['n76', 'n77', 'n78', 'n79', 'n80', 'n81', 'n82', 'n83', 'n84', 'n85', 'n86', 'n87', 'n88', 'n89', 'n90'],
                'id': 'n112',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n82',
                'normal': False,
                'normalizer': 'n112',
                'order': 32,
                'record': 'magnetic-double/2D2h-1p#',
                'symbol': "2D_2h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n32', 'n91', 'n92', 'n93'],
                'id': 'n113',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n83',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'double/2D10#',
                'symbol': '2D_10'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n33', 'n91', 'n94', 'n95'],
                'id': 'n114',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n84',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'double/2C10h#',
                'symbol': '2C_10h'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n34', 'n91', 'n96', 'n97'],
                'id': 'n115',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n85',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'double/2C10v#',
                'symbol': '2C_10v'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n35', 'n92', 'n94', 'n97'],
                'id': 'n116',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n86',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'double/2D5d#',
                'symbol': '2D_5d'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n36', 'n92', 'n95', 'n96'],
                'id': 'n117',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n87',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'double/2D5h#',
                'symbol': '2D_5h'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n37', 'n93', 'n94', 'n96'],
                'id': 'n118',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n88',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'double/2D5d#',
                'symbol': '2D_5d'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n38', 'n93', 'n95', 'n97'],
                'id': 'n119',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n89',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'double/2D5h#',
                'symbol': '2D_5h'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n39', 'n91', 'n98', 'n99'],
                'id': 'n120',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n90',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2C10-1p#',
                'symbol': "2C_101'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n40', 'n92', 'n98', 'n100'],
                'id': 'n121',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n91',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5-1p#',
                'symbol': "2D_51'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n41', 'n93', 'n98', 'n101'],
                'id': 'n122',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n92',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5-1p#',
                'symbol': "2D_51'"
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n42', 'n94', 'n98', 'n102'],
                'id': 'n123',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n93',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2S10-1p#',
                'symbol': "2S_101'"
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n43', 'n95', 'n98', 'n103'],
                'id': 'n124',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n94',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2C5h-1p#',
                'symbol': "2C_5h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n44', 'n96', 'n98', 'n104'],
                'id': 'n125',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n95',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2C5v-1p#',
                'symbol': "2C_5v1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n45', 'n97', 'n98', 'n105'],
                'id': 'n126',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n96',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2C5v-1p#',
                'symbol': "2C_5v1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n46', 'n91', 'n100', 'n101'],
                'id': 'n127',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n97',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D10-C10#',
                'symbol': '2D_10(C_10)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n47', 'n92', 'n99', 'n101'],
                'id': 'n128',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n98',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D10-D5#',
                'symbol': '2D_10(D_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n48', 'n93', 'n99', 'n100'],
                'id': 'n129',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n99',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D10-D5#',
                'symbol': '2D_10(D_5)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n49', 'n91', 'n102', 'n103'],
                'id': 'n130',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n100',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2C10h-C10#',
                'symbol': '2C_10h(C_10)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n50', 'n94', 'n99', 'n103', 'n106', 'n107'],
                'id': 'n131',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n101',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2C10h-S10#',
                'symbol': '2C_10h(S_10)'
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n51', 'n95', 'n99', 'n102'],
                'id': 'n132',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n102',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2C10h-C5h#',
                'symbol': '2C_10h(C_5h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n52', 'n91', 'n104', 'n105'],
                'id': 'n133',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n103',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2C10v-C10#',
                'symbol': '2C_10v(C_10)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n53', 'n96', 'n99', 'n105'],
                'id': 'n134',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n104',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2C10v-C5v#',
                'symbol': '2C_10v(C_5v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n54', 'n97', 'n99', 'n104'],
                'id': 'n135',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n105',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2C10v-C5v#',
                'symbol': '2C_10v(C_5v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n55', 'n92', 'n102', 'n105'],
                'id': 'n136',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n106',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5d-D5#',
                'symbol': '2D_5d(D_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n56', 'n94', 'n100', 'n105', 'n108', 'n109'],
                'id': 'n137',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n107',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5d-S10#',
                'symbol': '2D_5d(S_10)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n57', 'n97', 'n100', 'n102'],
                'id': 'n138',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n108',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5d-C5v#',
                'symbol': '2D_5d(C_5v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n58', 'n92', 'n103', 'n104'],
                'id': 'n139',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n109',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5h-D5#',
                'symbol': '2D_5h(D_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n59', 'n95', 'n100', 'n104'],
                'id': 'n140',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n110',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5h-C5h#',
                'symbol': '2D_5h(C_5h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n60', 'n96', 'n100', 'n103'],
                'id': 'n141',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n111',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5h-C5v#',
                'symbol': '2D_5h(C_5v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n61', 'n93', 'n102', 'n104'],
                'id': 'n142',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n112',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5d-D5#',
                'symbol': '2D_5d(D_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n62', 'n94', 'n101', 'n104', 'n110', 'n111'],
                'id': 'n143',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n113',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5d-S10#',
                'symbol': '2D_5d(S_10)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n63', 'n96', 'n101', 'n102'],
                'id': 'n144',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n114',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5d-C5v#',
                'symbol': '2D_5d(C_5v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n64', 'n93', 'n103', 'n105'],
                'id': 'n145',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n115',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5h-D5#',
                'symbol': '2D_5h(D_5)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n65', 'n95', 'n101', 'n105'],
                'id': 'n146',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n116',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5h-C5h#',
                'symbol': '2D_5h(C_5h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n66', 'n97', 'n101', 'n103'],
                'id': 'n147',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n117',
                'normal': True,
                'normalizer': 'n163',
                'order': 40,
                'record': 'magnetic-double/2D5h-C5v#',
                'symbol': '2D_5h(C_5v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n76', 'n113', 'n114', 'n115', 'n116', 'n117', 'n118', 'n119'],
                'id': 'n148',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n118',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'double/2D10h#',
                'symbol': '2D_10h'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n77', 'n113', 'n120', 'n121', 'n122', 'n127', 'n128', 'n129'],
                'id': 'n149',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n119',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D10-1p#',
                'symbol': "2D_101'"
            },
            {
                'centralizer': 'n150',
                'class_size': 1,
                'covers': ['n78', 'n114', 'n120', 'n123', 'n124', 'n130', 'n131', 'n132'],
                'id': 'n150',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n120',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2C10h-1p#',
                'symbol': "2C_10h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n79', 'n115', 'n120', 'n125', 'n126', 'n133', 'n134', 'n135'],
                'id': 'n151',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n121',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2C10v-1p#',
                'symbol': "2C_10v1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n80', 'n116', 'n121', 'n123', 'n126', 'n136', 'n137', 'n138'],
                'id': 'n152',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n122',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D5d-1p#',
                'symbol': "2D_5d1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n81', 'n117', 'n121', 'n124', 'n125', 'n139', 'n140', 'n141'],
                'id': 'n153',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n123',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D5h-1p#',
                'symbol': "2D_5h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n82', 'n118', 'n122', 'n123', 'n125', 'n142', 'n143', 'n144'],
                'id': 'n154',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n124',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D5d-1p#',
                'symbol': "2D_5d1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n83', 'n119', 'n122', 'n124', 'n126', 'n145', 'n146', 'n147'],
                'id': 'n155',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n125',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D5h-1p#',
                'symbol': "2D_5h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n84', 'n113', 'n130', 'n133', 'n136', 'n139', 'n142', 'n145'],
                'id': 'n156',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n126',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D10h-D10#',
                'symbol': '2D_10h(D_10)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n85', 'n114', 'n127', 'n133', 'n137', 'n140', 'n143', 'n146'],
                'id': 'n157',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n127',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D10h-C10h#',
                'symbol': '2D_10h(C_10h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n86', 'n115', 'n127', 'n130', 'n138', 'n141', 'n144', 'n147'],
                'id': 'n158',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n128',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D10h-C10v#',
                'symbol': '2D_10h(C_10v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n87', 'n116', 'n128', 'n131', 'n135', 'n139', 'n143', 'n147'],
                'id': 'n159',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n129',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D10h-D5d#',
                'symbol': '2D_10h(D_5d)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n88', 'n117', 'n128', 'n132', 'n134', 'n136', 'n144', 'n146'],
                'id': 'n160',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n130',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D10h-D5h#',
                'symbol': '2D_10h(D_5h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n89', 'n118', 'n129', 'n131', 'n134', 'n137', 'n141', 'n145'],
                'id': 'n161',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n131',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D10h-D5d#',
                'symbol': '2D_10h(D_5d)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n90', 'n119', 'n129', 'n132', 'n135', 'n138', 'n140', 'n142'],
                'id': 'n162',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n132',
                'normal': True,
                'normalizer': 'n163',
                'order': 80,
                'record': 'magnetic-double/2D10h-D5h#',
                'symbol': '2D_10h(D_5h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': [
                    'n112',
                    'n148',
                    'n149',
                    'n150',
                    'n151',
                    'n152',
                    'n153',
                    'n154',
                    'n155',
                    'n156',
                    'n157',
                    'n158',
                    'n159',
                    'n160',
                    'n161',
                    'n162'
                ],
                'id': 'n163',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n133',
                'normal': True,
                'normalizer': 'n163',
                'order': 160,
                'record': 'magnetic-double/2D10h-1p#',
                'symbol': "2D_10h1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E1hg',
            'symmetrized_cube': [
                {'corepresentation': 'E1hg', 'multiplicity': 1},
                {'corepresentation': 'E3hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E1g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E3hg',
            'symmetrized_cube': [
                {'corepresentation': 'E3hg', 'multiplicity': 1},
                {'corepresentation': 'E9hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E3g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E5hg',
            'symmetrized_cube': [{'corepresentation': 'E5hg', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'B1g', 'multiplicity': 1},
                {'corepresentation': 'B2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E7hg',
            'symmetrized_cube': [
                {'corepresentation': 'E1hg', 'multiplicity': 1},
                {'corepresentation': 'E7hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E3g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E9hg',
            'symmetrized_cube': [
                {'corepresentation': 'E7hg', 'multiplicity': 1},
                {'corepresentation': 'E9hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E1g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E1hu',
            'symmetrized_cube': [
                {'corepresentation': 'E1hu', 'multiplicity': 1},
                {'corepresentation': 'E3hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E1g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E3hu',
            'symmetrized_cube': [
                {'corepresentation': 'E3hu', 'multiplicity': 1},
                {'corepresentation': 'E9hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E3g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E5hu',
            'symmetrized_cube': [{'corepresentation': 'E5hu', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'B1g', 'multiplicity': 1},
                {'corepresentation': 'B2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E7hu',
            'symmetrized_cube': [
                {'corepresentation': 'E1hu', 'multiplicity': 1},
                {'corepresentation': 'E7hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E3g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E9hu',
            'symmetrized_cube': [
                {'corepresentation': 'E7hu', 'multiplicity': 1},
                {'corepresentation': 'E9hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E1g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2D10h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D10h-1p#/corepresentations',
    'vector_products': 'magnetic/D10h-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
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
            'level': 'E5hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E7hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E9hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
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
            'level': 'E5hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 4, '2,1': 4, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E7hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E9hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 17, '1,3': 0, '2,1': 0, '2,2': 23, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 17, '1,3': 17, '2,1': 17, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 17, '2,2': 23, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 23, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 1, 2, 1, 2]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [2, 4, 2, 2, 0, 0, 0, 1, 1, 3, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 1, 0, 1]}
            }
        }
    ]
}
