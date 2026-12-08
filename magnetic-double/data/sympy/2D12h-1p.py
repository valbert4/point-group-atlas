# 2D12h-1p (2D_12h1'): data/json/2D12h-1p.json as a Python dict of SymPy values.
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
            'class': 'C12',
            'element_order': 24,
            'inverse_class': 'bC12',
            'power_map': 'bC6'
        },
        {
            'ambivalent': False,
            'class': 'bC12',
            'element_order': 24,
            'inverse_class': 'C12',
            'power_map': 'bC6'
        },
        {
            'ambivalent': False,
            'class': 'C6',
            'element_order': 6,
            'inverse_class': 'bC6',
            'power_map': 'bC3'
        },
        {
            'ambivalent': False,
            'class': 'bC6',
            'element_order': 6,
            'inverse_class': 'C6',
            'power_map': 'bC3'
        },
        {
            'ambivalent': False,
            'class': 'C4',
            'element_order': 8,
            'inverse_class': 'bC4',
            'power_map': 'C2'
        },
        {
            'ambivalent': False,
            'class': 'bC4',
            'element_order': 8,
            'inverse_class': 'C4',
            'power_map': 'C2'
        },
        {
            'ambivalent': False,
            'class': 'C3',
            'element_order': 12,
            'inverse_class': 'bC3',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'bC3',
            'element_order': 12,
            'inverse_class': 'C3',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'C125',
            'element_order': 24,
            'inverse_class': 'bC125',
            'power_map': 'C6'
        },
        {
            'ambivalent': False,
            'class': 'bC125',
            'element_order': 24,
            'inverse_class': 'C125',
            'power_map': 'C6'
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
            'class': 'S12',
            'element_order': 24,
            'inverse_class': 'bS12',
            'power_map': 'C6'
        },
        {
            'ambivalent': False,
            'class': 'bS12',
            'element_order': 24,
            'inverse_class': 'S12',
            'power_map': 'C6'
        },
        {
            'ambivalent': False,
            'class': 'S6',
            'element_order': 12,
            'inverse_class': 'bS6',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'bS6',
            'element_order': 12,
            'inverse_class': 'S6',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'S4',
            'element_order': 8,
            'inverse_class': 'bS4',
            'power_map': 'C2'
        },
        {
            'ambivalent': False,
            'class': 'bS4',
            'element_order': 8,
            'inverse_class': 'S4',
            'power_map': 'C2'
        },
        {
            'ambivalent': False,
            'class': 'S3',
            'element_order': 6,
            'inverse_class': 'bS3',
            'power_map': 'bC3'
        },
        {
            'ambivalent': False,
            'class': 'bS3',
            'element_order': 6,
            'inverse_class': 'S3',
            'power_map': 'bC3'
        },
        {
            'ambivalent': False,
            'class': 'S125',
            'element_order': 24,
            'inverse_class': 'bS125',
            'power_map': 'bC6'
        },
        {
            'ambivalent': False,
            'class': 'bS125',
            'element_order': 24,
            'inverse_class': 'S125',
            'power_map': 'bC6'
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
            'E5g',
            'A1u',
            'A2u',
            'B1u',
            'B2u',
            'E1u',
            'E2u',
            'E3u',
            'E4u',
            'E5u',
            'E1hg',
            'E3hg',
            'E5hg',
            'E7hg',
            'E9hg',
            'E11hg',
            'E1hu',
            'E3hu',
            'E5hu',
            'E7hu',
            'E9hu',
            'E11hu'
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/7/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/9/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/11/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/13/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/15/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/17/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/18/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/19/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/20/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/21/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/47/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/48/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/49/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/50/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/51/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/52/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/53/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/54/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/55/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/56/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/57/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/59/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/60/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/61/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/62/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/63/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/64/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/65/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/66/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/67/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/68/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/69/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/70/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/71/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/72/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/73/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/74/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/75/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/76/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/77/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/78/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/79/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/80/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/81/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/82/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/83/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/84/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/85/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/86/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/87/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/88/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/89/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/90/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/91/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/92/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/93/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/94/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/95/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/96/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/97/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/98/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/99/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/100/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/101/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/102/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/103/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/104/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/105/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/106/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/107/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/108/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/109/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/110/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/111/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/113/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/114/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/115/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/116/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/117/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/119/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/120/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/121/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/122/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/123/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/125/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/126/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/127/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/128/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/129/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/155/couplings/0',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/156/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/157/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/158/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/159/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/160/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/161/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/162/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/163/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/164/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/165/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/166/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/167/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/167/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/168/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/168/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/169/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/170/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/171/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/172/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/173/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/174/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/175/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/175/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/176/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/177/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/178/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/179/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/179/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/180/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/180/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/181/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/181/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/182/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/183/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/183/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/184/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/184/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/185/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/185/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/186/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/186/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/187/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/187/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/188/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/188/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/189/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/189/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/190/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/190/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/191/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/191/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/192/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/192/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/193/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/193/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/194/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/194/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/195/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/196/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/196/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/197/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/198/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/199/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/200/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/201/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/202/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/203/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/204/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E3hg',
                'couplings': [
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/205/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/206/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/207/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/208/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/209/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/210/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/211/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/212/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/213/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/214/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/215/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/215/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/216/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/216/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/216/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/217/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/217/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/218/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/219/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/219/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/220/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/220/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/221/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/221/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/221/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/222/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/222/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/222/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/223/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/223/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/224/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/224/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/225/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/225/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/226/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/226/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/227/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/227/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/227/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/228/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/228/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/228/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/229/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/229/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/230/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/230/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E9hg',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/231/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/231/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/231/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/232/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/232/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/233/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/233/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/234/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/234/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/234/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/235/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/235/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/236/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/236/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/237/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/237/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/237/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/238/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/238/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/239/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/239/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/239/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E7hg',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/240/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/240/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/240/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/241/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/241/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/242/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/242/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/243/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/243/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/244/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/244/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/245/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/245/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/245/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/246/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/246/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/246/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/247/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/247/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/248/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/248/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/249/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/249/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/249/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/250/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/250/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/251/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/251/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/252/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/252/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/253/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/253/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/254/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/254/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/254/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/255/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/255/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/255/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/256/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/256/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/257/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/257/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/258/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/258/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/258/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/259/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/259/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/260/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/260/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/261/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/261/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/261/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/262/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/262/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/263/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/263/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/264/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/264/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/264/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/265/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/265/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E11hg',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/266/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/266/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/266/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/267/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/267/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/267/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E3hu',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/268/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/268/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/269/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/269/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/270/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/270/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/271/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/271/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/272/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/272/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/272/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/273/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/273/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/273/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/274/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/274/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/275/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/275/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/276/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/276/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/277/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/277/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/278/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/278/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/278/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/279/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/279/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/279/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/280/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/280/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/281/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/281/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E9hu',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/282/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/282/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/282/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/283/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/283/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/284/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/284/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/284/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E7hu',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/285/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/285/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/285/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/286/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/286/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/287/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/287/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/288/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/288/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/288/couplings/2',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/289/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/289/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7hu',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/290/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/290/couplings/1',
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
                        'pointer': 'double/2D12h#/clebsch_gordan/products/291/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/291/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/291/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9hu',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/292/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/292/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11hu',
                'b': 'E11hu',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/293/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/293/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12h#/clebsch_gordan/products/293/couplings/2',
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-2,1),
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-2,1),
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-2,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-2,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-2,1),
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-2,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,24)) + Rational(1,1)*exp(2*pi*I*Rational(3,24)) + Rational(-1,1)*exp(2*pi*I*Rational(7,24))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,24)) + Rational(-1,1)*exp(2*pi*I*Rational(3,24)) + Rational(1,1)*exp(2*pi*I*Rational(7,24))),
                Rational(0,1),
                Rational(0,1)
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
            ['C2p'],
            ['C2pp'],
            ['i'],
            ['bi'],
            ['sh'],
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
            ['sv'],
            ['sd']
        ],
        'rows': [
            ['E1hg'],
            ['E3hg'],
            ['E5hg'],
            ['E7hg'],
            ['E9hg'],
            ['E11hg'],
            ['E1hu'],
            ['E3hu'],
            ['E5hu'],
            ['E7hu'],
            ['E9hu'],
            ['E11hu']
        ]
    },
    'corepresentations': [
        {
            'N': 'double/2D12h#/clebsch_gordan/products/216/couplings/0',
            'case': 'a',
            'irrep': 'E1hg'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/228/couplings/0',
            'case': 'a',
            'irrep': 'E3hg'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/239/couplings/0',
            'case': 'a',
            'irrep': 'E5hg'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/249/couplings/0',
            'case': 'a',
            'irrep': 'E7hg'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/258/couplings/0',
            'case': 'a',
            'irrep': 'E9hg'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/266/couplings/0',
            'case': 'a',
            'irrep': 'E11hg'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/273/couplings/0',
            'case': 'a',
            'irrep': 'E1hu'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/279/couplings/0',
            'case': 'a',
            'irrep': 'E3hu'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/284/couplings/0',
            'case': 'a',
            'irrep': 'E5hu'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/288/couplings/0',
            'case': 'a',
            'irrep': 'E7hu'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/291/couplings/0',
            'case': 'a',
            'irrep': 'E9hu'
        },
        {
            'N': 'double/2D12h#/clebsch_gordan/products/293/couplings/0',
            'case': 'a',
            'irrep': 'E11hu'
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
            'E5g',
            'A1u',
            'A2u',
            'B1u',
            'B2u',
            'E1u',
            'E2u',
            'E3u',
            'E4u',
            'E5u',
            'E1hg',
            'E3hg',
            'E5hg',
            'E7hg',
            'E9hg',
            'E11hg',
            'E1hu',
            'E3hu',
            'E5hu',
            'E7hu',
            'E9hu',
            'E11hu'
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
                'b': 'E11hg',
                'terms': [{'corepresentation': 'E11hg', 'multiplicity': 1}]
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
                'a': 'A1g',
                'b': 'E11hu',
                'terms': [{'corepresentation': 'E11hu', 'multiplicity': 1}]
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
                'b': 'E11hg',
                'terms': [{'corepresentation': 'E11hg', 'multiplicity': 1}]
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
                'a': 'A2g',
                'b': 'E11hu',
                'terms': [{'corepresentation': 'E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E11hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E11hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E11hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E11hu',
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
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E9hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E9hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E7hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E7hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E9hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E7hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E9hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E7hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E11hu',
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
                'b': 'E11hg',
                'terms': [{'corepresentation': 'E11hu', 'multiplicity': 1}]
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
                'a': 'A1u',
                'b': 'E11hu',
                'terms': [{'corepresentation': 'E11hg', 'multiplicity': 1}]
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
                'b': 'E11hg',
                'terms': [{'corepresentation': 'E11hu', 'multiplicity': 1}]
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
                'a': 'A2u',
                'b': 'E11hu',
                'terms': [{'corepresentation': 'E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E11hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E11hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E11hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E3hg',
                'terms': [{'corepresentation': 'E9hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E7hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E7hg',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E9hg',
                'terms': [{'corepresentation': 'E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E11hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E11hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E3hu',
                'terms': [{'corepresentation': 'E9hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E7hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E7hu',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E9hu',
                'terms': [{'corepresentation': 'E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E11hu',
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
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E9hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E9hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E7hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E7hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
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
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E9hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E3hg',
                'terms': [
                    {'corepresentation': 'E7hu', 'multiplicity': 1},
                    {'corepresentation': 'E11hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'E9hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'E3hu', 'multiplicity': 1},
                    {'corepresentation': 'E7hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E9hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E7hg', 'multiplicity': 1},
                    {'corepresentation': 'E11hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'E9hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E3hg', 'multiplicity': 1},
                    {'corepresentation': 'E7hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E11hu',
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
                    {'corepresentation': 'E4g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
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
                    {'corepresentation': 'E4u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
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
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E4g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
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
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hg',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E4u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E3g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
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
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E1u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E3u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E7hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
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
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E1u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hg',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E9hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E4u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hg',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E11hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E3hu',
                'terms': [
                    {'corepresentation': 'E4u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E3u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hg',
                'b': 'E11hu',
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
                    {'corepresentation': 'E4g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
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
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3hu',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E4g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E3g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hu',
                'b': 'E7hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hu',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7hu',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hu',
                'b': 'E9hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9hu',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11hu',
                'b': 'E11hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D12h#',
        'abstract_type': 'Z_2 x (Z_3 : ((Z_8 x Z_2) : Z_2))',
        'centralizer': {'normalizer_index': 48, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D12h-1p#',
        'gap_smallgroup_id': [192, 1300],
        'hermann_mauguin': "^d12/mmm1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "2D_24h1'"},
        'symbol': "2D_12h1'",
        'symmetry_number': 'rotation/D12h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 26}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 52,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [13, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2D12h#/invariants/binary',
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
                            'degree': 24
                        }
                    ],
                    'irrep': 'A2g',
                    'module': 'double/2D12h#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 12},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 14}
                    ],
                    'irrep': 'B1g',
                    'module': 'double/2D12h#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 12
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 14
                        }
                    ],
                    'irrep': 'B2g',
                    'module': 'double/2D12h#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': 'double/2D12h#/invariants/molien',
        'two_vectors': 'magnetic/D12h-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D12h-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D12h-1p.json.gz',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1]}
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
                        {'corepresentation': 'E5g', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1, 0, 0, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]}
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
                        {'corepresentation': 'E5g', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1, 0, 0, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E11hg',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1]}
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
                        {'corepresentation': 'E5g', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1, 0, 0, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]}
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
                        {'corepresentation': 'E5g', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1, 0, 0, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E11hu',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 4, 0, 2, 0, 0, 0, 0, 0, 1, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 2, 0, 4]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2D12h#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {
                'E11hg': 0,
                'E11hu': 0,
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
                'E11hg': 0,
                'E11hu': 0,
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
                'E11hg': 0,
                'E11hu': 0,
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
                'E11hg': 0,
                'E11hu': 0,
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
                'E11hg': 0,
                'E11hu': 0,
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
                'E11hg': 1,
                'E11hu': 0,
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
                'E11hg': 2,
                'E11hu': 0,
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
            }
        ],
        'twoJ_max': 13,
        'u': [
            {
                'E11hg': 0,
                'E11hu': 0,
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
                'E11hg': 0,
                'E11hu': 0,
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
                'E11hg': 0,
                'E11hu': 0,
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
                'E11hg': 0,
                'E11hu': 0,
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
                'E11hg': 0,
                'E11hu': 0,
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
                'E11hg': 0,
                'E11hu': 1,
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
                'E11hg': 0,
                'E11hu': 2,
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
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D12h-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n265',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n265',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n265',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n265',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n265',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n265',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n265',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n265',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n252',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n252',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n119',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n119',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n121',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n121',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n252',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n252',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n119',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n119',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n121',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n09',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n121',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': True,
                'normalizer': 'n265',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n265',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n01'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n195',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n01'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n197',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n265',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n265',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n265',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n01'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n195',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n01'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n197',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n265',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n265',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n01', 'n04'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n265',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n01', 'n05'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n195',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n01', 'n06'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n197',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n265',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n265',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n01', 'n07'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n265',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n01', 'n08'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n195',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n01', 'n09'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n197',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n252',
                'class_size': 2,
                'covers': ['n02', 'n04', 'n07'],
                'id': 'n26',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n252',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n252',
                'class_size': 2,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n27',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n252',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n119',
                'class_size': 12,
                'covers': ['n02', 'n05', 'n08'],
                'id': 'n28',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': False,
                'normalizer': 'n119',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n119',
                'class_size': 12,
                'covers': ['n03', 'n05', 'n08'],
                'id': 'n29',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': False,
                'normalizer': 'n119',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n121',
                'class_size': 12,
                'covers': ['n02', 'n06', 'n09'],
                'id': 'n30',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n55',
                'normal': False,
                'normalizer': 'n121',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n121',
                'class_size': 12,
                'covers': ['n03', 'n06', 'n09'],
                'id': 'n31',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n55',
                'normal': False,
                'normalizer': 'n121',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n01', 'n10'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': True,
                'normalizer': 'n265',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n02', 'n10'],
                'id': 'n33',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n63',
                'normal': True,
                'normalizer': 'n265',
                'order': 6,
                'record': 'double/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n03', 'n10'],
                'id': 'n34',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n63',
                'normal': True,
                'normalizer': 'n265',
                'order': 6,
                'record': 'double/S6b#',
                'symbol': 'S_6b'
            },
            {
                'centralizer': 'n252',
                'class_size': 2,
                'covers': ['n04', 'n10'],
                'id': 'n35',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n68',
                'normal': False,
                'normalizer': 'n252',
                'order': 6,
                'record': 'magnetic-double/C6-C3#',
                'symbol': 'C_6(C_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 4,
                'covers': ['n05', 'n10'],
                'id': 'n36',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n69',
                'normal': False,
                'normalizer': 'n220',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 4,
                'covers': ['n06', 'n10'],
                'id': 'n37',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n70',
                'normal': False,
                'normalizer': 'n222',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n252',
                'class_size': 2,
                'covers': ['n07', 'n10'],
                'id': 'n38',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n72',
                'normal': False,
                'normalizer': 'n252',
                'order': 6,
                'record': 'magnetic-double/C3h-C3#',
                'symbol': 'C_3h(C_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 4,
                'covers': ['n08', 'n10'],
                'id': 'n39',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n73',
                'normal': False,
                'normalizer': 'n220',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 4,
                'covers': ['n09', 'n10'],
                'id': 'n40',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n74',
                'normal': False,
                'normalizer': 'n222',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n11'],
                'id': 'n41',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n11', 'n12'],
                'id': 'n42',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n249',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n11', 'n13'],
                'id': 'n43',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n249',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n11', 'n14', 'n15'],
                'id': 'n44',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n11'],
                'id': 'n45',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'double/2S4#',
                'symbol': '2S_4'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n11', 'n16'],
                'id': 'n46',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n249',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n11', 'n17'],
                'id': 'n47',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n249',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n12', 'n14', 'n16'],
                'id': 'n48',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n12', 'n15', 'n16'],
                'id': 'n49',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n13', 'n14', 'n17'],
                'id': 'n50',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n13', 'n15', 'n17'],
                'id': 'n51',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n11', 'n18', 'n19'],
                'id': 'n52',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n12', 'n18', 'n20'],
                'id': 'n53',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n13', 'n18', 'n21'],
                'id': 'n54',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n265',
                'class_size': 1,
                'covers': ['n14', 'n18', 'n22'],
                'id': 'n55',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'magnetic-double/2S2-1p#',
                'symbol': "2S_21'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n15', 'n18', 'n23'],
                'id': 'n56',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n16', 'n18', 'n24'],
                'id': 'n57',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n17', 'n18', 'n25'],
                'id': 'n58',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n34',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n11'],
                'id': 'n59',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'magnetic-double/2C4-C2#',
                'symbol': '2C_4(C_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n11', 'n20'],
                'id': 'n60',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': False,
                'normalizer': 'n249',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n12', 'n19', 'n20'],
                'id': 'n61',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n11', 'n21'],
                'id': 'n62',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n38',
                'normal': False,
                'normalizer': 'n249',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n13', 'n19', 'n21'],
                'id': 'n63',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n39',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n11', 'n22', 'n23'],
                'id': 'n64',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n14', 'n19', 'n23', 'n26', 'n27'],
                'id': 'n65',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n15', 'n19', 'n22'],
                'id': 'n66',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n42',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n11'],
                'id': 'n67',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n43',
                'normal': True,
                'normalizer': 'n265',
                'order': 8,
                'record': 'magnetic-double/2S4-C2#',
                'symbol': '2S_4(C_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n11', 'n24'],
                'id': 'n68',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n44',
                'normal': False,
                'normalizer': 'n249',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n16', 'n19', 'n24'],
                'id': 'n69',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n11', 'n25'],
                'id': 'n70',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': False,
                'normalizer': 'n249',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n17', 'n19', 'n25'],
                'id': 'n71',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n47',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n12', 'n22', 'n24'],
                'id': 'n72',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n48',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n14', 'n20', 'n24', 'n28', 'n29'],
                'id': 'n73',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n16', 'n20', 'n22'],
                'id': 'n74',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n50',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n12', 'n23', 'n24'],
                'id': 'n75',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n51',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n15', 'n20', 'n24'],
                'id': 'n76',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n52',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n16', 'n20', 'n23'],
                'id': 'n77',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n53',
                'normal': False,
                'normalizer': 'n195',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n13', 'n22', 'n25'],
                'id': 'n78',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n54',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n14', 'n21', 'n25', 'n30', 'n31'],
                'id': 'n79',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n55',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n17', 'n21', 'n22'],
                'id': 'n80',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n56',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n13', 'n23', 'n25'],
                'id': 'n81',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n57',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n15', 'n21', 'n25'],
                'id': 'n82',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n58',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n17', 'n21', 'n23'],
                'id': 'n83',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n59',
                'normal': False,
                'normalizer': 'n197',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n11', 'n32'],
                'id': 'n84',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n60',
                'normal': True,
                'normalizer': 'n265',
                'order': 12,
                'record': 'double/2C6#',
                'symbol': '2C_6'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n12', 'n32'],
                'id': 'n85',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n61',
                'normal': False,
                'normalizer': 'n254',
                'order': 12,
                'record': 'double/2D3#',
                'symbol': '2D_3'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n13', 'n32'],
                'id': 'n86',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n62',
                'normal': False,
                'normalizer': 'n256',
                'order': 12,
                'record': 'double/2D3#',
                'symbol': '2D_3'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n14', 'n32', 'n33', 'n34'],
                'id': 'n87',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n63',
                'normal': True,
                'normalizer': 'n265',
                'order': 12,
                'record': 'double/2S6#',
                'symbol': '2S_6'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n15', 'n32'],
                'id': 'n88',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n64',
                'normal': True,
                'normalizer': 'n265',
                'order': 12,
                'record': 'double/2C3h#',
                'symbol': '2C_3h'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n16', 'n32'],
                'id': 'n89',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n65',
                'normal': False,
                'normalizer': 'n254',
                'order': 12,
                'record': 'double/2C3v#',
                'symbol': '2C_3v'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n17', 'n32'],
                'id': 'n90',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n66',
                'normal': False,
                'normalizer': 'n256',
                'order': 12,
                'record': 'double/2C3v#',
                'symbol': '2C_3v'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n18', 'n32'],
                'id': 'n91',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n67',
                'normal': True,
                'normalizer': 'n265',
                'order': 12,
                'record': 'magnetic-double/2C3-1p#',
                'symbol': "2C_31'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n19', 'n32', 'n35'],
                'id': 'n92',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n68',
                'normal': True,
                'normalizer': 'n265',
                'order': 12,
                'record': 'magnetic-double/2C6-C3#',
                'symbol': '2C_6(C_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n20', 'n32', 'n36'],
                'id': 'n93',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n69',
                'normal': False,
                'normalizer': 'n254',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n21', 'n32', 'n37'],
                'id': 'n94',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n70',
                'normal': False,
                'normalizer': 'n256',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n22', 'n32'],
                'id': 'n95',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n71',
                'normal': True,
                'normalizer': 'n265',
                'order': 12,
                'record': 'magnetic-double/2S6-C3#',
                'symbol': '2S_6(C_3)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n23', 'n32', 'n38'],
                'id': 'n96',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n72',
                'normal': True,
                'normalizer': 'n265',
                'order': 12,
                'record': 'magnetic-double/2C3h-C3#',
                'symbol': '2C_3h(C_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n24', 'n32', 'n39'],
                'id': 'n97',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n73',
                'normal': False,
                'normalizer': 'n254',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n25', 'n32', 'n40'],
                'id': 'n98',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n74',
                'normal': False,
                'normalizer': 'n256',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n252',
                'class_size': 2,
                'covers': ['n26', 'n33', 'n35', 'n38'],
                'id': 'n99',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n142',
                'normal': False,
                'normalizer': 'n252',
                'order': 12,
                'record': 'magnetic-double/C6h-S6#',
                'symbol': 'C_6h(S_6)'
            },
            {
                'centralizer': 'n252',
                'class_size': 2,
                'covers': ['n27', 'n34', 'n35', 'n38'],
                'id': 'n100',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n142',
                'normal': False,
                'normalizer': 'n252',
                'order': 12,
                'record': 'magnetic-double/C6h-S6b#',
                'symbol': 'C_6h(S_6)b'
            },
            {
                'centralizer': 'n55',
                'class_size': 4,
                'covers': ['n28', 'n33', 'n36', 'n39'],
                'id': 'n101',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n150',
                'normal': False,
                'normalizer': 'n220',
                'order': 12,
                'record': 'magnetic-double/D3d-S6#',
                'symbol': 'D_3d(S_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 4,
                'covers': ['n29', 'n34', 'n36', 'n39'],
                'id': 'n102',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n150',
                'normal': False,
                'normalizer': 'n220',
                'order': 12,
                'record': 'magnetic-double/D3d-S6b#',
                'symbol': 'D_3d(S_6)b'
            },
            {
                'centralizer': 'n55',
                'class_size': 4,
                'covers': ['n30', 'n33', 'n37', 'n40'],
                'id': 'n103',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n156',
                'normal': False,
                'normalizer': 'n222',
                'order': 12,
                'record': 'magnetic-double/D3d-S6#',
                'symbol': 'D_3d(S_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 4,
                'covers': ['n31', 'n34', 'n37', 'n40'],
                'id': 'n104',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n156',
                'normal': False,
                'normalizer': 'n222',
                'order': 12,
                'record': 'magnetic-double/D3d-S6b#',
                'symbol': 'D_3d(S_6)b'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n41', 'n42', 'n43'],
                'id': 'n105',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n75',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'double/2D4#',
                'symbol': '2D_4'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n41', 'n44', 'n45'],
                'id': 'n106',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n76',
                'normal': True,
                'normalizer': 'n265',
                'order': 16,
                'record': 'double/2C4h#',
                'symbol': '2C_4h'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n41', 'n46', 'n47'],
                'id': 'n107',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n77',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'double/2C4v#',
                'symbol': '2C_4v'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n42', 'n44', 'n46', 'n48', 'n49'],
                'id': 'n108',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n78',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'double/2D2h#',
                'symbol': '2D_2h'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n42', 'n45', 'n47'],
                'id': 'n109',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n79',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'double/2D2d#',
                'symbol': '2D_2d'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n43', 'n44', 'n47', 'n50', 'n51'],
                'id': 'n110',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n80',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'double/2D2h#',
                'symbol': '2D_2h'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n43', 'n45', 'n46'],
                'id': 'n111',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n81',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'double/2D2d#',
                'symbol': '2D_2d'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n41', 'n52', 'n59'],
                'id': 'n112',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n82',
                'normal': True,
                'normalizer': 'n265',
                'order': 16,
                'record': 'magnetic-double/2C4-1p#',
                'symbol': "2C_41'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n42', 'n52', 'n53', 'n60', 'n61'],
                'id': 'n113',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n83',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2-1p#',
                'symbol': "2D_21'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n43', 'n52', 'n54', 'n62', 'n63'],
                'id': 'n114',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n84',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2-1p#',
                'symbol': "2D_21'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n44', 'n52', 'n55', 'n56', 'n64', 'n65', 'n66'],
                'id': 'n115',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n85',
                'normal': True,
                'normalizer': 'n265',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n45', 'n52', 'n67'],
                'id': 'n116',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n86',
                'normal': True,
                'normalizer': 'n265',
                'order': 16,
                'record': 'magnetic-double/2S4-1p#',
                'symbol': "2S_41'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n46', 'n52', 'n57', 'n68', 'n69'],
                'id': 'n117',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n87',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n47', 'n52', 'n58', 'n70', 'n71'],
                'id': 'n118',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n88',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n119',
                'class_size': 6,
                'covers': ['n48', 'n53', 'n55', 'n57', 'n72', 'n73', 'n74'],
                'id': 'n119',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n89',
                'normal': False,
                'normalizer': 'n195',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n49', 'n53', 'n56', 'n57', 'n75', 'n76', 'n77'],
                'id': 'n120',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n90',
                'normal': False,
                'normalizer': 'n195',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n121',
                'class_size': 6,
                'covers': ['n50', 'n54', 'n55', 'n58', 'n78', 'n79', 'n80'],
                'id': 'n121',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n91',
                'normal': False,
                'normalizer': 'n197',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n51', 'n54', 'n56', 'n58', 'n81', 'n82', 'n83'],
                'id': 'n122',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n92',
                'normal': False,
                'normalizer': 'n197',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n41', 'n60', 'n62'],
                'id': 'n123',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n93',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D4-C4#',
                'symbol': '2D_4(C_4)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n42', 'n59', 'n62'],
                'id': 'n124',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n94',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D4-D2#',
                'symbol': '2D_4(D_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n43', 'n59', 'n60'],
                'id': 'n125',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n95',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D4-D2#',
                'symbol': '2D_4(D_2)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n41', 'n64', 'n67'],
                'id': 'n126',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n96',
                'normal': True,
                'normalizer': 'n265',
                'order': 16,
                'record': 'magnetic-double/2C4h-C4#',
                'symbol': '2C_4h(C_4)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n44', 'n59', 'n67'],
                'id': 'n127',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n97',
                'normal': True,
                'normalizer': 'n265',
                'order': 16,
                'record': 'magnetic-double/2C4h-C2h#',
                'symbol': '2C_4h(C_2h)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n45', 'n59', 'n64'],
                'id': 'n128',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n98',
                'normal': True,
                'normalizer': 'n265',
                'order': 16,
                'record': 'magnetic-double/2C4h-S4#',
                'symbol': '2C_4h(S_4)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n41', 'n68', 'n70'],
                'id': 'n129',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n99',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n46', 'n59', 'n70'],
                'id': 'n130',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n100',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2C4v-C2v#',
                'symbol': '2C_4v(C_2v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n47', 'n59', 'n68'],
                'id': 'n131',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n101',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2C4v-C2v#',
                'symbol': '2C_4v(C_2v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n42', 'n64', 'n68', 'n72', 'n75'],
                'id': 'n132',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n102',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2h-D2#',
                'symbol': '2D_2h(D_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n44', 'n60', 'n68', 'n73', 'n76'],
                'id': 'n133',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n103',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n46', 'n60', 'n64', 'n74', 'n77'],
                'id': 'n134',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n104',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n48', 'n61', 'n65', 'n69', 'n73', 'n75', 'n77'],
                'id': 'n135',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n105',
                'normal': False,
                'normalizer': 'n195',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n49', 'n61', 'n66', 'n69', 'n72', 'n74', 'n76'],
                'id': 'n136',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n106',
                'normal': False,
                'normalizer': 'n195',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n42', 'n67', 'n70'],
                'id': 'n137',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n107',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2d-D2#',
                'symbol': '2D_2d(D_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n45', 'n60', 'n70'],
                'id': 'n138',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n108',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n47', 'n60', 'n67'],
                'id': 'n139',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n109',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2d-C2v#',
                'symbol': '2D_2d(C_2v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n43', 'n64', 'n70', 'n78', 'n81'],
                'id': 'n140',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n110',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2h-D2#',
                'symbol': '2D_2h(D_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n44', 'n62', 'n70', 'n79', 'n82'],
                'id': 'n141',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n111',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n47', 'n62', 'n64', 'n80', 'n83'],
                'id': 'n142',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n112',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n50', 'n63', 'n65', 'n71', 'n79', 'n81', 'n83'],
                'id': 'n143',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n113',
                'normal': False,
                'normalizer': 'n197',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 6,
                'covers': ['n51', 'n63', 'n66', 'n71', 'n78', 'n80', 'n82'],
                'id': 'n144',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n114',
                'normal': False,
                'normalizer': 'n197',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n43', 'n67', 'n68'],
                'id': 'n145',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n115',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2d-D2#',
                'symbol': '2D_2d(D_2)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n45', 'n62', 'n68'],
                'id': 'n146',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n116',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n46', 'n62', 'n67'],
                'id': 'n147',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n117',
                'normal': False,
                'normalizer': 'n249',
                'order': 16,
                'record': 'magnetic-double/2D2d-C2v#',
                'symbol': '2D_2d(C_2v)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n41', 'n84'],
                'id': 'n148',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n118',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'double/2C12#',
                'symbol': '2C_12'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n42', 'n84', 'n85'],
                'id': 'n149',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n119',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'double/2D6#',
                'symbol': '2D_6'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n43', 'n84', 'n86'],
                'id': 'n150',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n120',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'double/2D6#',
                'symbol': '2D_6'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n44', 'n84', 'n87', 'n88'],
                'id': 'n151',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n121',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'double/2C6h#',
                'symbol': '2C_6h'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n45', 'n84'],
                'id': 'n152',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n122',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'double/2S12#',
                'symbol': '2S_12'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n46', 'n84', 'n89'],
                'id': 'n153',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n123',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'double/2C6v#',
                'symbol': '2C_6v'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n47', 'n84', 'n90'],
                'id': 'n154',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n124',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'double/2C6v#',
                'symbol': '2C_6v'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n48', 'n85', 'n87', 'n89'],
                'id': 'n155',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n125',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'double/2D3d#',
                'symbol': '2D_3d'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n49', 'n85', 'n88', 'n89'],
                'id': 'n156',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n126',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'double/2D3h#',
                'symbol': '2D_3h'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n50', 'n86', 'n87', 'n90'],
                'id': 'n157',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n127',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'double/2D3d#',
                'symbol': '2D_3d'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n51', 'n86', 'n88', 'n90'],
                'id': 'n158',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n128',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'double/2D3h#',
                'symbol': '2D_3h'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n52', 'n84', 'n91', 'n92'],
                'id': 'n159',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n129',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2C6-1p#',
                'symbol': "2C_61'"
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n53', 'n85', 'n91', 'n93'],
                'id': 'n160',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n130',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'magnetic-double/2D3-1p#',
                'symbol': "2D_31'"
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n54', 'n86', 'n91', 'n94'],
                'id': 'n161',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n131',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'magnetic-double/2D3-1p#',
                'symbol': "2D_31'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n55', 'n87', 'n91', 'n95'],
                'id': 'n162',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n132',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2S6-1p#',
                'symbol': "2S_61'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n56', 'n88', 'n91', 'n96'],
                'id': 'n163',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n133',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2C3h-1p#',
                'symbol': "2C_3h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n57', 'n89', 'n91', 'n97'],
                'id': 'n164',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n134',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'magnetic-double/2C3v-1p#',
                'symbol': "2C_3v1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n58', 'n90', 'n91', 'n98'],
                'id': 'n165',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n135',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'magnetic-double/2C3v-1p#',
                'symbol': "2C_3v1'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n59', 'n84'],
                'id': 'n166',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n136',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2C12-C6#',
                'symbol': '2C_12(C_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n60', 'n84', 'n93'],
                'id': 'n167',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n137',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2D6-C6#',
                'symbol': '2D_6(C_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n61', 'n85', 'n92', 'n93'],
                'id': 'n168',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n138',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'magnetic-double/2D6-D3#',
                'symbol': '2D_6(D_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n62', 'n84', 'n94'],
                'id': 'n169',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n139',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2D6-C6#',
                'symbol': '2D_6(C_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n63', 'n86', 'n92', 'n94'],
                'id': 'n170',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n140',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'magnetic-double/2D6-D3#',
                'symbol': '2D_6(D_3)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n64', 'n84', 'n95', 'n96'],
                'id': 'n171',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n141',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2C6h-C6#',
                'symbol': '2C_6h(C_6)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n65', 'n87', 'n92', 'n96', 'n99', 'n100'],
                'id': 'n172',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n142',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2C6h-S6#',
                'symbol': '2C_6h(S_6)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n66', 'n88', 'n92', 'n95'],
                'id': 'n173',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n143',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2C6h-C3h#',
                'symbol': '2C_6h(C_3h)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n67', 'n84'],
                'id': 'n174',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n144',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2S12-C6#',
                'symbol': '2S_12(C_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n68', 'n84', 'n97'],
                'id': 'n175',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n145',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2C6v-C6#',
                'symbol': '2C_6v(C_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n69', 'n89', 'n92', 'n97'],
                'id': 'n176',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n146',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'magnetic-double/2C6v-C3v#',
                'symbol': '2C_6v(C_3v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n70', 'n84', 'n98'],
                'id': 'n177',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n147',
                'normal': True,
                'normalizer': 'n265',
                'order': 24,
                'record': 'magnetic-double/2C6v-C6#',
                'symbol': '2C_6v(C_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n71', 'n90', 'n92', 'n98'],
                'id': 'n178',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n148',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'magnetic-double/2C6v-C3v#',
                'symbol': '2C_6v(C_3v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n72', 'n85', 'n95', 'n97'],
                'id': 'n179',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n149',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'magnetic-double/2D3d-D3#',
                'symbol': '2D_3d(D_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n73', 'n87', 'n93', 'n97', 'n101', 'n102'],
                'id': 'n180',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n150',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'magnetic-double/2D3d-S6#',
                'symbol': '2D_3d(S_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n74', 'n89', 'n93', 'n95'],
                'id': 'n181',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n151',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'magnetic-double/2D3d-C3v#',
                'symbol': '2D_3d(C_3v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n75', 'n85', 'n96', 'n97'],
                'id': 'n182',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n152',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'magnetic-double/2D3h-D3#',
                'symbol': '2D_3h(D_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n76', 'n88', 'n93', 'n97'],
                'id': 'n183',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n153',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'magnetic-double/2D3h-C3h#',
                'symbol': '2D_3h(C_3h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n77', 'n89', 'n93', 'n96'],
                'id': 'n184',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n154',
                'normal': False,
                'normalizer': 'n254',
                'order': 24,
                'record': 'magnetic-double/2D3h-C3v#',
                'symbol': '2D_3h(C_3v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n78', 'n86', 'n95', 'n98'],
                'id': 'n185',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n155',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'magnetic-double/2D3d-D3#',
                'symbol': '2D_3d(D_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n79', 'n87', 'n94', 'n98', 'n103', 'n104'],
                'id': 'n186',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n156',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'magnetic-double/2D3d-S6#',
                'symbol': '2D_3d(S_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n80', 'n90', 'n94', 'n95'],
                'id': 'n187',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n157',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'magnetic-double/2D3d-C3v#',
                'symbol': '2D_3d(C_3v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n81', 'n86', 'n96', 'n98'],
                'id': 'n188',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n158',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'magnetic-double/2D3h-D3#',
                'symbol': '2D_3h(D_3)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n82', 'n88', 'n94', 'n98'],
                'id': 'n189',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n159',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'magnetic-double/2D3h-C3h#',
                'symbol': '2D_3h(C_3h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n83', 'n90', 'n94', 'n96'],
                'id': 'n190',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n160',
                'normal': False,
                'normalizer': 'n256',
                'order': 24,
                'record': 'magnetic-double/2D3h-C3v#',
                'symbol': '2D_3h(C_3v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n105', 'n106', 'n107', 'n108', 'n109', 'n110', 'n111'],
                'id': 'n191',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n161',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'double/2D4h#',
                'symbol': '2D_4h'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n105', 'n112', 'n113', 'n114', 'n123', 'n124', 'n125'],
                'id': 'n192',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n162',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D4-1p#',
                'symbol': "2D_41'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n106', 'n112', 'n115', 'n116', 'n126', 'n127', 'n128'],
                'id': 'n193',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n163',
                'normal': True,
                'normalizer': 'n265',
                'order': 32,
                'record': 'magnetic-double/2C4h-1p#',
                'symbol': "2C_4h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n107', 'n112', 'n117', 'n118', 'n129', 'n130', 'n131'],
                'id': 'n194',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n164',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2C4v-1p#',
                'symbol': "2C_4v1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n108', 'n113', 'n115', 'n117', 'n119', 'n120', 'n132', 'n133', 'n134', 'n135', 'n136'],
                'id': 'n195',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n165',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D2h-1p#',
                'symbol': "2D_2h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n109', 'n113', 'n116', 'n118', 'n137', 'n138', 'n139'],
                'id': 'n196',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n166',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D2d-1p#',
                'symbol': "2D_2d1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n110', 'n114', 'n115', 'n118', 'n121', 'n122', 'n140', 'n141', 'n142', 'n143', 'n144'],
                'id': 'n197',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n167',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D2h-1p#',
                'symbol': "2D_2h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n111', 'n114', 'n116', 'n117', 'n145', 'n146', 'n147'],
                'id': 'n198',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n168',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D2d-1p#',
                'symbol': "2D_2d1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n105', 'n126', 'n129', 'n132', 'n137', 'n140', 'n145'],
                'id': 'n199',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n169',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D4h-D4#',
                'symbol': '2D_4h(D_4)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n106', 'n123', 'n129', 'n133', 'n138', 'n141', 'n146'],
                'id': 'n200',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n170',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D4h-C4h#',
                'symbol': '2D_4h(C_4h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n107', 'n123', 'n126', 'n134', 'n139', 'n142', 'n147'],
                'id': 'n201',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n171',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D4h-C4v#',
                'symbol': '2D_4h(C_4v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n108', 'n124', 'n127', 'n130', 'n137', 'n141', 'n147'],
                'id': 'n202',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n172',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D4h-D2h#',
                'symbol': '2D_4h(D_2h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n109', 'n124', 'n128', 'n131', 'n132', 'n142', 'n146'],
                'id': 'n203',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n173',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D4h-D2d#',
                'symbol': '2D_4h(D_2d)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n110', 'n125', 'n127', 'n131', 'n133', 'n139', 'n145'],
                'id': 'n204',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n174',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D4h-D2h#',
                'symbol': '2D_4h(D_2h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': ['n111', 'n125', 'n128', 'n130', 'n134', 'n138', 'n140'],
                'id': 'n205',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n175',
                'normal': False,
                'normalizer': 'n249',
                'order': 32,
                'record': 'magnetic-double/2D4h-D2d#',
                'symbol': '2D_4h(D_2d)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n105', 'n148', 'n149', 'n150'],
                'id': 'n206',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n176',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'double/2D12#',
                'symbol': '2D_12'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n106', 'n148', 'n151', 'n152'],
                'id': 'n207',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n177',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'double/2C12h#',
                'symbol': '2C_12h'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n107', 'n148', 'n153', 'n154'],
                'id': 'n208',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n178',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'double/2C12v#',
                'symbol': '2C_12v'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n108', 'n149', 'n151', 'n153', 'n155', 'n156'],
                'id': 'n209',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n179',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'double/2D6h#',
                'symbol': '2D_6h'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n109', 'n149', 'n152', 'n154'],
                'id': 'n210',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n180',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'double/2D6d#',
                'symbol': '2D_6d'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n110', 'n150', 'n151', 'n154', 'n157', 'n158'],
                'id': 'n211',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n181',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'double/2D6h#',
                'symbol': '2D_6h'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n111', 'n150', 'n152', 'n153'],
                'id': 'n212',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n182',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'double/2D6d#',
                'symbol': '2D_6d'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n112', 'n148', 'n159', 'n166'],
                'id': 'n213',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n183',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2C12-1p#',
                'symbol': "2C_121'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n113', 'n149', 'n159', 'n160', 'n167', 'n168'],
                'id': 'n214',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n184',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6-1p#',
                'symbol': "2D_61'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n114', 'n150', 'n159', 'n161', 'n169', 'n170'],
                'id': 'n215',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n185',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6-1p#',
                'symbol': "2D_61'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n115', 'n151', 'n159', 'n162', 'n163', 'n171', 'n172', 'n173'],
                'id': 'n216',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n186',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2C6h-1p#',
                'symbol': "2C_6h1'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n116', 'n152', 'n159', 'n174'],
                'id': 'n217',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n187',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2S12-1p#',
                'symbol': "2S_121'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n117', 'n153', 'n159', 'n164', 'n175', 'n176'],
                'id': 'n218',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n188',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2C6v-1p#',
                'symbol': "2C_6v1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n118', 'n154', 'n159', 'n165', 'n177', 'n178'],
                'id': 'n219',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n189',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2C6v-1p#',
                'symbol': "2C_6v1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n119', 'n155', 'n160', 'n162', 'n164', 'n179', 'n180', 'n181'],
                'id': 'n220',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n190',
                'normal': False,
                'normalizer': 'n254',
                'order': 48,
                'record': 'magnetic-double/2D3d-1p#',
                'symbol': "2D_3d1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n120', 'n156', 'n160', 'n163', 'n164', 'n182', 'n183', 'n184'],
                'id': 'n221',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n191',
                'normal': False,
                'normalizer': 'n254',
                'order': 48,
                'record': 'magnetic-double/2D3h-1p#',
                'symbol': "2D_3h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n121', 'n157', 'n161', 'n162', 'n165', 'n185', 'n186', 'n187'],
                'id': 'n222',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n192',
                'normal': False,
                'normalizer': 'n256',
                'order': 48,
                'record': 'magnetic-double/2D3d-1p#',
                'symbol': "2D_3d1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n122', 'n158', 'n161', 'n163', 'n165', 'n188', 'n189', 'n190'],
                'id': 'n223',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n193',
                'normal': False,
                'normalizer': 'n256',
                'order': 48,
                'record': 'magnetic-double/2D3h-1p#',
                'symbol': "2D_3h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n123', 'n148', 'n167', 'n169'],
                'id': 'n224',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n194',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D12-C12#',
                'symbol': '2D_12(C_12)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n124', 'n149', 'n166', 'n169'],
                'id': 'n225',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n195',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D12-D6#',
                'symbol': '2D_12(D_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n125', 'n150', 'n166', 'n167'],
                'id': 'n226',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n196',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D12-D6#',
                'symbol': '2D_12(D_6)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n126', 'n148', 'n171', 'n174'],
                'id': 'n227',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n197',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2C12h-C12#',
                'symbol': '2C_12h(C_12)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n127', 'n151', 'n166', 'n174'],
                'id': 'n228',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n198',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2C12h-C6h#',
                'symbol': '2C_12h(C_6h)'
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n128', 'n152', 'n166', 'n171'],
                'id': 'n229',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n199',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2C12h-S12#',
                'symbol': '2C_12h(S_12)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n129', 'n148', 'n175', 'n177'],
                'id': 'n230',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n200',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2C12v-C12#',
                'symbol': '2C_12v(C_12)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n130', 'n153', 'n166', 'n177'],
                'id': 'n231',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n201',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2C12v-C6v#',
                'symbol': '2C_12v(C_6v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n131', 'n154', 'n166', 'n175'],
                'id': 'n232',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n202',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2C12v-C6v#',
                'symbol': '2C_12v(C_6v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n132', 'n149', 'n171', 'n175', 'n179', 'n182'],
                'id': 'n233',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n203',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6h-D6#',
                'symbol': '2D_6h(D_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n133', 'n151', 'n167', 'n175', 'n180', 'n183'],
                'id': 'n234',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n204',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6h-C6h#',
                'symbol': '2D_6h(C_6h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n134', 'n153', 'n167', 'n171', 'n181', 'n184'],
                'id': 'n235',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n205',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6h-C6v#',
                'symbol': '2D_6h(C_6v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n135', 'n155', 'n168', 'n172', 'n176', 'n180', 'n182', 'n184'],
                'id': 'n236',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n206',
                'normal': False,
                'normalizer': 'n254',
                'order': 48,
                'record': 'magnetic-double/2D6h-D3d#',
                'symbol': '2D_6h(D_3d)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n136', 'n156', 'n168', 'n173', 'n176', 'n179', 'n181', 'n183'],
                'id': 'n237',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n207',
                'normal': False,
                'normalizer': 'n254',
                'order': 48,
                'record': 'magnetic-double/2D6h-D3h#',
                'symbol': '2D_6h(D_3h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n137', 'n149', 'n174', 'n177'],
                'id': 'n238',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n208',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6d-D6#',
                'symbol': '2D_6d(D_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n138', 'n152', 'n167', 'n177'],
                'id': 'n239',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n209',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6d-S12#',
                'symbol': '2D_6d(S_12)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n139', 'n154', 'n167', 'n174'],
                'id': 'n240',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n210',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6d-C6v#',
                'symbol': '2D_6d(C_6v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n140', 'n150', 'n171', 'n177', 'n185', 'n188'],
                'id': 'n241',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n211',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6h-D6#',
                'symbol': '2D_6h(D_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n141', 'n151', 'n169', 'n177', 'n186', 'n189'],
                'id': 'n242',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n212',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6h-C6h#',
                'symbol': '2D_6h(C_6h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n142', 'n154', 'n169', 'n171', 'n187', 'n190'],
                'id': 'n243',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n213',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6h-C6v#',
                'symbol': '2D_6h(C_6v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n143', 'n157', 'n170', 'n172', 'n178', 'n186', 'n188', 'n190'],
                'id': 'n244',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n214',
                'normal': False,
                'normalizer': 'n256',
                'order': 48,
                'record': 'magnetic-double/2D6h-D3d#',
                'symbol': '2D_6h(D_3d)'
            },
            {
                'centralizer': 'n55',
                'class_size': 2,
                'covers': ['n144', 'n158', 'n170', 'n173', 'n178', 'n185', 'n187', 'n189'],
                'id': 'n245',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n215',
                'normal': False,
                'normalizer': 'n256',
                'order': 48,
                'record': 'magnetic-double/2D6h-D3h#',
                'symbol': '2D_6h(D_3h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n145', 'n150', 'n174', 'n175'],
                'id': 'n246',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n216',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6d-D6#',
                'symbol': '2D_6d(D_6)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n146', 'n152', 'n169', 'n175'],
                'id': 'n247',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n217',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6d-S12#',
                'symbol': '2D_6d(S_12)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n147', 'n153', 'n169', 'n174'],
                'id': 'n248',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n218',
                'normal': True,
                'normalizer': 'n265',
                'order': 48,
                'record': 'magnetic-double/2D6d-C6v#',
                'symbol': '2D_6d(C_6v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 3,
                'covers': [
                    'n191',
                    'n192',
                    'n193',
                    'n194',
                    'n195',
                    'n196',
                    'n197',
                    'n198',
                    'n199',
                    'n200',
                    'n201',
                    'n202',
                    'n203',
                    'n204',
                    'n205'
                ],
                'id': 'n249',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n219',
                'normal': False,
                'normalizer': 'n249',
                'order': 64,
                'record': 'magnetic-double/2D4h-1p#',
                'symbol': "2D_4h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n191', 'n206', 'n207', 'n208', 'n209', 'n210', 'n211', 'n212'],
                'id': 'n250',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n220',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'double/2D12h#',
                'symbol': '2D_12h'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n192', 'n206', 'n213', 'n214', 'n215', 'n224', 'n225', 'n226'],
                'id': 'n251',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n221',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D12-1p#',
                'symbol': "2D_121'"
            },
            {
                'centralizer': 'n252',
                'class_size': 1,
                'covers': ['n193', 'n207', 'n213', 'n216', 'n217', 'n227', 'n228', 'n229'],
                'id': 'n252',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n222',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2C12h-1p#',
                'symbol': "2C_12h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n194', 'n208', 'n213', 'n218', 'n219', 'n230', 'n231', 'n232'],
                'id': 'n253',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n223',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2C12v-1p#',
                'symbol': "2C_12v1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n195', 'n209', 'n214', 'n216', 'n218', 'n220', 'n221', 'n233', 'n234', 'n235', 'n236', 'n237'],
                'id': 'n254',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n224',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D6h-1p#',
                'symbol': "2D_6h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n196', 'n210', 'n214', 'n217', 'n219', 'n238', 'n239', 'n240'],
                'id': 'n255',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n225',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D6d-1p#',
                'symbol': "2D_6d1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n197', 'n211', 'n215', 'n216', 'n219', 'n222', 'n223', 'n241', 'n242', 'n243', 'n244', 'n245'],
                'id': 'n256',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n226',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D6h-1p#',
                'symbol': "2D_6h1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n198', 'n212', 'n215', 'n217', 'n218', 'n246', 'n247', 'n248'],
                'id': 'n257',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n227',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D6d-1p#',
                'symbol': "2D_6d1'"
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n199', 'n206', 'n227', 'n230', 'n233', 'n238', 'n241', 'n246'],
                'id': 'n258',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n228',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D12h-D12#',
                'symbol': '2D_12h(D_12)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n200', 'n207', 'n224', 'n230', 'n234', 'n239', 'n242', 'n247'],
                'id': 'n259',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n229',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D12h-C12h#',
                'symbol': '2D_12h(C_12h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n201', 'n208', 'n224', 'n227', 'n235', 'n240', 'n243', 'n248'],
                'id': 'n260',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n230',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D12h-C12v#',
                'symbol': '2D_12h(C_12v)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n202', 'n209', 'n225', 'n228', 'n231', 'n238', 'n242', 'n248'],
                'id': 'n261',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n231',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D12h-D6h#',
                'symbol': '2D_12h(D_6h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n203', 'n210', 'n225', 'n229', 'n232', 'n233', 'n243', 'n247'],
                'id': 'n262',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n232',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D12h-D6d#',
                'symbol': '2D_12h(D_6d)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n204', 'n211', 'n226', 'n228', 'n232', 'n234', 'n240', 'n246'],
                'id': 'n263',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n233',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D12h-D6h#',
                'symbol': '2D_12h(D_6h)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': ['n205', 'n212', 'n226', 'n229', 'n231', 'n235', 'n239', 'n241'],
                'id': 'n264',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n234',
                'normal': True,
                'normalizer': 'n265',
                'order': 96,
                'record': 'magnetic-double/2D12h-D6d#',
                'symbol': '2D_12h(D_6d)'
            },
            {
                'centralizer': 'n55',
                'class_size': 1,
                'covers': [
                    'n249',
                    'n250',
                    'n251',
                    'n252',
                    'n253',
                    'n254',
                    'n255',
                    'n256',
                    'n257',
                    'n258',
                    'n259',
                    'n260',
                    'n261',
                    'n262',
                    'n263',
                    'n264'
                ],
                'id': 'n265',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n235',
                'normal': True,
                'normalizer': 'n265',
                'order': 192,
                'record': 'magnetic-double/2D12h-1p#',
                'symbol': "2D_12h1'"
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
            'symmetrized_cube': [
                {'corepresentation': 'E5hg', 'multiplicity': 1},
                {'corepresentation': 'E9hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E5g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E7hg',
            'symmetrized_cube': [
                {'corepresentation': 'E3hg', 'multiplicity': 1},
                {'corepresentation': 'E7hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E5g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E9hg',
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
            'corepresentation': 'E11hg',
            'symmetrized_cube': [
                {'corepresentation': 'E9hg', 'multiplicity': 1},
                {'corepresentation': 'E11hg', 'multiplicity': 1}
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
            'symmetrized_cube': [
                {'corepresentation': 'E5hu', 'multiplicity': 1},
                {'corepresentation': 'E9hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E5g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E7hu',
            'symmetrized_cube': [
                {'corepresentation': 'E3hu', 'multiplicity': 1},
                {'corepresentation': 'E7hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E5g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E9hu',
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
            'corepresentation': 'E11hu',
            'symmetrized_cube': [
                {'corepresentation': 'E9hu', 'multiplicity': 1},
                {'corepresentation': 'E11hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E1g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2D12h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D12h-1p#/corepresentations',
    'vector_products': 'magnetic/D12h-1p#/fusion',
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 0, 1]},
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
            'level': 'E5hg',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 0, 0, 1, 0, 1]},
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
            'level': 'E7hg',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 0, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': 'E9hg',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': 'E11hg',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 0, 1]},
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
            'level': 'E5hu',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 0, 0, 1, 0, 1]},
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
            'level': 'E7hu',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 0, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': 'E9hu',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
            'level': 'E11hu',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [2, 4, 2, 2, 0, 0, 0, 0, 0, 1, 1, 3, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]}
            }
        }
    ]
}
