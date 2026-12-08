# 2D12d-1p (2D_12d1'): data/json/2D12d-1p.json as a Python dict of SymPy values.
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
            'ambivalent': False,
            'class': 'S24',
            'element_order': 48,
            'inverse_class': 'bS24',
            'power_map': 'C12'
        },
        {
            'ambivalent': False,
            'class': 'bS24',
            'element_order': 48,
            'inverse_class': 'S24',
            'power_map': 'C12'
        },
        {
            'ambivalent': False,
            'class': 'S8',
            'element_order': 16,
            'inverse_class': 'bS8',
            'power_map': 'C4'
        },
        {
            'ambivalent': False,
            'class': 'bS8',
            'element_order': 16,
            'inverse_class': 'S8',
            'power_map': 'C4'
        },
        {
            'ambivalent': False,
            'class': 'S245',
            'element_order': 48,
            'inverse_class': 'bS245',
            'power_map': 'C125'
        },
        {
            'ambivalent': False,
            'class': 'bS245',
            'element_order': 48,
            'inverse_class': 'S245',
            'power_map': 'C125'
        },
        {
            'ambivalent': False,
            'class': 'S247',
            'element_order': 48,
            'inverse_class': 'bS247',
            'power_map': 'bC125'
        },
        {
            'ambivalent': False,
            'class': 'bS247',
            'element_order': 48,
            'inverse_class': 'S247',
            'power_map': 'bC125'
        },
        {
            'ambivalent': False,
            'class': 'S83',
            'element_order': 16,
            'inverse_class': 'bS83',
            'power_map': 'bC4'
        },
        {
            'ambivalent': False,
            'class': 'bS83',
            'element_order': 16,
            'inverse_class': 'S83',
            'power_map': 'bC4'
        },
        {
            'ambivalent': False,
            'class': 'S2411',
            'element_order': 48,
            'inverse_class': 'bS2411',
            'power_map': 'bC12'
        },
        {
            'ambivalent': False,
            'class': 'bS2411',
            'element_order': 48,
            'inverse_class': 'S2411',
            'power_map': 'bC12'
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
            'A1',
            'A2',
            'B1',
            'B2',
            'E1',
            'E2',
            'E3',
            'E4',
            'E5',
            'E6',
            'E7',
            'E8',
            'E9',
            'E10',
            'E11',
            'E1h',
            'E3h',
            'E5h',
            'E7h',
            'E9h',
            'E11h',
            'E13h',
            'E15h',
            'E17h',
            'E19h',
            'E21h',
            'E23h'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'A1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/48/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/49/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/50/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/52/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/53/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/54/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/55/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/56/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/57/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/59/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/60/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/61/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/62/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/63/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/64/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/65/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/66/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/67/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/68/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/69/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/70/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/71/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/72/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/73/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/74/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/75/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/76/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/77/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/78/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/79/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/80/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/81/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/82/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/83/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/84/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/85/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/86/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/87/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/88/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/89/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/90/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/91/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/92/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/93/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/94/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/95/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/96/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/97/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/98/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/99/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/100/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/101/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/102/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/103/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/104/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/105/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/106/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/107/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/108/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/109/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/110/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/111/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/112/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/113/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/114/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/115/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/116/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/117/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/118/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E6',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/119/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/120/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/121/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/122/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/123/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/124/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/125/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/126/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/127/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/128/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/129/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/130/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/131/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/132/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/133/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/134/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/135/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/136/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/137/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/138/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/139/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/140/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/141/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/142/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E8',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/143/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/144/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/145/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/146/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/147/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/148/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/149/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/150/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/151/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/152/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/153/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/154/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/155/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/156/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/157/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/158/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/159/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/160/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/161/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/162/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/163/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/164/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/165/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/166/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E10',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/167/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/167/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/168/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/168/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/169/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/170/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/171/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/172/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/173/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/174/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/175/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/175/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/176/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/177/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/178/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/179/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E23h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/179/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/180/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/180/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/180/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/181/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/181/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/182/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/183/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/183/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/184/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/184/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/185/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/185/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/186/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/186/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/187/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/187/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/188/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/188/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/189/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/189/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/190/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/190/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/191/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/191/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/191/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/192/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/192/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/192/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/193/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/193/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/194/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/194/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/195/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/196/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/196/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/197/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/198/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/199/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/200/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/201/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/201/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/202/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/203/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/203/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/204/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/205/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/206/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/207/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/208/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/209/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/210/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/210/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/211/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/212/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/213/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/213/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/214/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/215/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/215/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/216/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/216/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/217/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/217/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/218/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/218/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/219/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/219/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/220/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/220/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/221/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/221/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/222/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/222/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/222/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/223/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/223/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/224/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/224/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/225/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/225/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/225/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/226/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/226/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/227/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/227/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/228/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/228/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/229/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/229/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/230/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/230/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/230/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/231/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/231/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/231/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/232/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/232/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/233/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/233/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/234/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/234/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/235/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/235/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/236/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/236/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/237/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/237/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/237/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E10',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/238/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/238/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/239/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/239/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/240/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/240/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/241/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/241/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/242/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/242/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/243/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/243/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/243/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E8',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/244/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/244/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/245/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/245/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/246/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/246/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/247/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/247/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/248/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/248/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/248/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/249/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/249/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/250/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/250/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/251/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/251/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/252/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/252/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/252/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/253/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/253/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/254/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/254/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/255/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/255/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/255/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/256/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/256/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E23h',
                'b': 'E23h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/257/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/257/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D12d#/clebsch_gordan/products/257/couplings/2',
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
                (Rational(1,1)*exp(2*pi*I*Rational(11,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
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
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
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
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(11,48)) + Rational(1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(11,48)) + Rational(-1,1)*exp(2*pi*I*Rational(13,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(9,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,48)) + Rational(-1,1)*exp(2*pi*I*Rational(5,48)) + Rational(1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,48)) + Rational(1,1)*exp(2*pi*I*Rational(5,48)) + Rational(-1,1)*exp(2*pi*I*Rational(11,48))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,48)) + Rational(-1,1)*exp(2*pi*I*Rational(7,48)) + Rational(1,1)*exp(2*pi*I*Rational(15,48))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,48)) + Rational(1,1)*exp(2*pi*I*Rational(7,48)) + Rational(-1,1)*exp(2*pi*I*Rational(15,48))),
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
            ['sd']
        ],
        'rows': [
            ['E1h'],
            ['E3h'],
            ['E5h'],
            ['E7h'],
            ['E9h'],
            ['E11h'],
            ['E13h'],
            ['E15h'],
            ['E17h'],
            ['E19h'],
            ['E21h'],
            ['E23h']
        ]
    },
    'corepresentations': [
        {
            'N': 'double/2D12d#/clebsch_gordan/products/180/couplings/0',
            'case': 'a',
            'irrep': 'E1h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/192/couplings/0',
            'case': 'a',
            'irrep': 'E3h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/203/couplings/0',
            'case': 'a',
            'irrep': 'E5h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/213/couplings/0',
            'case': 'a',
            'irrep': 'E7h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/222/couplings/0',
            'case': 'a',
            'irrep': 'E9h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/230/couplings/0',
            'case': 'a',
            'irrep': 'E11h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/237/couplings/0',
            'case': 'a',
            'irrep': 'E13h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/243/couplings/0',
            'case': 'a',
            'irrep': 'E15h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/248/couplings/0',
            'case': 'a',
            'irrep': 'E17h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/252/couplings/0',
            'case': 'a',
            'irrep': 'E19h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/255/couplings/0',
            'case': 'a',
            'irrep': 'E21h'
        },
        {
            'N': 'double/2D12d#/clebsch_gordan/products/257/couplings/0',
            'case': 'a',
            'irrep': 'E23h'
        }
    ],
    'fusion': {
        'corepresentations': [
            'A1',
            'A2',
            'B1',
            'B2',
            'E1',
            'E2',
            'E3',
            'E4',
            'E5',
            'E6',
            'E7',
            'E8',
            'E9',
            'E10',
            'E11',
            'E1h',
            'E3h',
            'E5h',
            'E7h',
            'E9h',
            'E11h',
            'E13h',
            'E15h',
            'E17h',
            'E19h',
            'E21h',
            'E23h'
        ],
        'products': [
            {'a': 'A1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E7h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E9h', 'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]},
            {
                'a': 'A1',
                'b': 'E11h',
                'terms': [{'corepresentation': 'E11h', 'multiplicity': 1}]
            },
            {
                'a': 'A1',
                'b': 'E13h',
                'terms': [{'corepresentation': 'E13h', 'multiplicity': 1}]
            },
            {
                'a': 'A1',
                'b': 'E15h',
                'terms': [{'corepresentation': 'E15h', 'multiplicity': 1}]
            },
            {
                'a': 'A1',
                'b': 'E17h',
                'terms': [{'corepresentation': 'E17h', 'multiplicity': 1}]
            },
            {
                'a': 'A1',
                'b': 'E19h',
                'terms': [{'corepresentation': 'E19h', 'multiplicity': 1}]
            },
            {
                'a': 'A1',
                'b': 'E21h',
                'terms': [{'corepresentation': 'E21h', 'multiplicity': 1}]
            },
            {
                'a': 'A1',
                'b': 'E23h',
                'terms': [{'corepresentation': 'E23h', 'multiplicity': 1}]
            },
            {'a': 'A2', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E7h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E9h', 'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]},
            {
                'a': 'A2',
                'b': 'E11h',
                'terms': [{'corepresentation': 'E11h', 'multiplicity': 1}]
            },
            {
                'a': 'A2',
                'b': 'E13h',
                'terms': [{'corepresentation': 'E13h', 'multiplicity': 1}]
            },
            {
                'a': 'A2',
                'b': 'E15h',
                'terms': [{'corepresentation': 'E15h', 'multiplicity': 1}]
            },
            {
                'a': 'A2',
                'b': 'E17h',
                'terms': [{'corepresentation': 'E17h', 'multiplicity': 1}]
            },
            {
                'a': 'A2',
                'b': 'E19h',
                'terms': [{'corepresentation': 'E19h', 'multiplicity': 1}]
            },
            {
                'a': 'A2',
                'b': 'E21h',
                'terms': [{'corepresentation': 'E21h', 'multiplicity': 1}]
            },
            {
                'a': 'A2',
                'b': 'E23h',
                'terms': [{'corepresentation': 'E23h', 'multiplicity': 1}]
            },
            {'a': 'B1', 'b': 'E1h', 'terms': [{'corepresentation': 'E23h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E3h', 'terms': [{'corepresentation': 'E21h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E5h', 'terms': [{'corepresentation': 'E19h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E7h', 'terms': [{'corepresentation': 'E17h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E9h', 'terms': [{'corepresentation': 'E15h', 'multiplicity': 1}]},
            {
                'a': 'B1',
                'b': 'E11h',
                'terms': [{'corepresentation': 'E13h', 'multiplicity': 1}]
            },
            {
                'a': 'B1',
                'b': 'E13h',
                'terms': [{'corepresentation': 'E11h', 'multiplicity': 1}]
            },
            {'a': 'B1', 'b': 'E15h', 'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E17h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E19h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E21h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E23h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E1h', 'terms': [{'corepresentation': 'E23h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E3h', 'terms': [{'corepresentation': 'E21h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E5h', 'terms': [{'corepresentation': 'E19h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E7h', 'terms': [{'corepresentation': 'E17h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E9h', 'terms': [{'corepresentation': 'E15h', 'multiplicity': 1}]},
            {
                'a': 'B2',
                'b': 'E11h',
                'terms': [{'corepresentation': 'E13h', 'multiplicity': 1}]
            },
            {
                'a': 'B2',
                'b': 'E13h',
                'terms': [{'corepresentation': 'E11h', 'multiplicity': 1}]
            },
            {'a': 'B2', 'b': 'E15h', 'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E17h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E19h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E21h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E23h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {
                'a': 'E1',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E21h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E19h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E17h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E17h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E19h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E17h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E8',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E17h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E19h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E17h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E10',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E17h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E19h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E21h', 'multiplicity': 1},
                    {'corepresentation': 'E23h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E6', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E5', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E5', 'multiplicity': 1},
                    {'corepresentation': 'E8', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E8', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E10', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E10', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E6', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E7', 'multiplicity': 1},
                    {'corepresentation': 'E8', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E5', 'multiplicity': 1},
                    {'corepresentation': 'E10', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E8', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E10', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E6', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E8', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E7', 'multiplicity': 1},
                    {'corepresentation': 'E10', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E8', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E10', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E8', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E9', 'multiplicity': 1},
                    {'corepresentation': 'E10', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E5', 'multiplicity': 1},
                    {'corepresentation': 'E10', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E8', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E10', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E7', 'multiplicity': 1},
                    {'corepresentation': 'E10', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E5', 'multiplicity': 1},
                    {'corepresentation': 'E8', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E9', 'multiplicity': 1},
                    {'corepresentation': 'E10', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E7', 'multiplicity': 1},
                    {'corepresentation': 'E8', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E5', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E10', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E8', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E6', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E8', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E6', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E17h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E17h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E6', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E17h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E17h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E19h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E19h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E19h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E21h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E9', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E21h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E23h',
                'b': 'E23h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E11', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D12d#',
        'abstract_type': 'Z_3 : (QD_32 : Z_2)',
        'centralizer': {'normalizer_index': 48, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D12d-1p#',
        'gap_smallgroup_id': [192, 463],
        'hermann_mauguin': "^d-242m1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "2D_24h1'"},
        'symbol': "2D_12d1'",
        'symmetry_number': 'rotation/D12d#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 48},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 50}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 100,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [25, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2D12d#/invariants/binary',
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
                            'degree': 48
                        }
                    ],
                    'irrep': 'A2',
                    'module': 'double/2D12d#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 24},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 26}
                    ],
                    'irrep': 'B1',
                    'module': 'double/2D12d#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 24
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 26
                        }
                    ],
                    'irrep': 'B2',
                    'module': 'double/2D12d#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': 'double/2D12d#/invariants/molien',
        'two_vectors': 'magnetic/D12d-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D12d-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D12d-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E11', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E3h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E9', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E7', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E7h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E5', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E9h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E3', 'multiplicity': 1}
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
                    'magnetic': {'count': [0, 1, 0, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E11h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E13h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E15h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E3', 'multiplicity': 1}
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
                    'magnetic': {'count': [0, 1, 0, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E17h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E5', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E19h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E7', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E21h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E9', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                    }
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E23h',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E11', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]
                    }
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A1', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 1},
                        {'corepresentation': 'E11', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 24], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]
                    }
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1', 'multiplicity': 2},
                        {'corepresentation': 'E2', 'multiplicity': 1},
                        {'corepresentation': 'E11', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 2},
                        {'corepresentation': 'E2', 'multiplicity': 1},
                        {'corepresentation': 'E9', 'multiplicity': 1},
                        {'corepresentation': 'E11', 'multiplicity': 2}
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
                    'electric': {
                        'denominator': [2, 24],
                        'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2]
                    },
                    'magnetic': {
                        'denominator': [2, 24],
                        'numerator': [0, 4, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 4, 0, 3, 0, 1, 0, 0, 0, 0, 1, 0, 3]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 24],
                        'numerator': [0, 0, 3, 0, 1, 0, 0, 0, 0, 1, 0, 3, 0, 4, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 4]
                    }
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2D12d#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {
                'E11h': 0,
                'E13h': 0,
                'E15h': 0,
                'E17h': 0,
                'E19h': 0,
                'E1h': 1,
                'E21h': 0,
                'E23h': 0,
                'E3h': 0,
                'E5h': 0,
                'E7h': 0,
                'E9h': 0
            },
            {
                'E11h': 0,
                'E13h': 0,
                'E15h': 0,
                'E17h': 0,
                'E19h': 0,
                'E1h': 1,
                'E21h': 0,
                'E23h': 0,
                'E3h': 1,
                'E5h': 0,
                'E7h': 0,
                'E9h': 0
            },
            {
                'E11h': 0,
                'E13h': 0,
                'E15h': 0,
                'E17h': 0,
                'E19h': 0,
                'E1h': 1,
                'E21h': 0,
                'E23h': 0,
                'E3h': 1,
                'E5h': 1,
                'E7h': 0,
                'E9h': 0
            },
            {
                'E11h': 0,
                'E13h': 0,
                'E15h': 0,
                'E17h': 0,
                'E19h': 0,
                'E1h': 1,
                'E21h': 0,
                'E23h': 0,
                'E3h': 1,
                'E5h': 1,
                'E7h': 1,
                'E9h': 0
            },
            {
                'E11h': 0,
                'E13h': 0,
                'E15h': 0,
                'E17h': 0,
                'E19h': 0,
                'E1h': 1,
                'E21h': 0,
                'E23h': 0,
                'E3h': 1,
                'E5h': 1,
                'E7h': 1,
                'E9h': 1
            },
            {
                'E11h': 1,
                'E13h': 0,
                'E15h': 0,
                'E17h': 0,
                'E19h': 0,
                'E1h': 1,
                'E21h': 0,
                'E23h': 0,
                'E3h': 1,
                'E5h': 1,
                'E7h': 1,
                'E9h': 1
            },
            {
                'E11h': 1,
                'E13h': 1,
                'E15h': 0,
                'E17h': 0,
                'E19h': 0,
                'E1h': 1,
                'E21h': 0,
                'E23h': 0,
                'E3h': 1,
                'E5h': 1,
                'E7h': 1,
                'E9h': 1
            }
        ],
        'twoJ_max': 13,
        'u': [
            {
                'E11h': 0,
                'E13h': 0,
                'E15h': 0,
                'E17h': 0,
                'E19h': 0,
                'E1h': 0,
                'E21h': 0,
                'E23h': 1,
                'E3h': 0,
                'E5h': 0,
                'E7h': 0,
                'E9h': 0
            },
            {
                'E11h': 0,
                'E13h': 0,
                'E15h': 0,
                'E17h': 0,
                'E19h': 0,
                'E1h': 0,
                'E21h': 1,
                'E23h': 1,
                'E3h': 0,
                'E5h': 0,
                'E7h': 0,
                'E9h': 0
            },
            {
                'E11h': 0,
                'E13h': 0,
                'E15h': 0,
                'E17h': 0,
                'E19h': 1,
                'E1h': 0,
                'E21h': 1,
                'E23h': 1,
                'E3h': 0,
                'E5h': 0,
                'E7h': 0,
                'E9h': 0
            },
            {
                'E11h': 0,
                'E13h': 0,
                'E15h': 0,
                'E17h': 1,
                'E19h': 1,
                'E1h': 0,
                'E21h': 1,
                'E23h': 1,
                'E3h': 0,
                'E5h': 0,
                'E7h': 0,
                'E9h': 0
            },
            {
                'E11h': 0,
                'E13h': 0,
                'E15h': 1,
                'E17h': 1,
                'E19h': 1,
                'E1h': 0,
                'E21h': 1,
                'E23h': 1,
                'E3h': 0,
                'E5h': 0,
                'E7h': 0,
                'E9h': 0
            },
            {
                'E11h': 0,
                'E13h': 1,
                'E15h': 1,
                'E17h': 1,
                'E19h': 1,
                'E1h': 0,
                'E21h': 1,
                'E23h': 1,
                'E3h': 0,
                'E5h': 0,
                'E7h': 0,
                'E9h': 0
            },
            {
                'E11h': 1,
                'E13h': 1,
                'E15h': 1,
                'E17h': 1,
                'E19h': 1,
                'E1h': 0,
                'E21h': 1,
                'E23h': 1,
                'E3h': 0,
                'E5h': 0,
                'E7h': 0,
                'E9h': 0
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D12d-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n83',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n83',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n83',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n83',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n78',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n78',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n21',
                'class_size': 24,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n21',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n22',
                'class_size': 24,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n22',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n83',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n83',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n21',
                'class_size': 12,
                'covers': ['n01'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n39',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n22',
                'class_size': 12,
                'covers': ['n01'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n40',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n83',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n83',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n83',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n21',
                'class_size': 12,
                'covers': ['n01', 'n03'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n39',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n22',
                'class_size': 12,
                'covers': ['n01', 'n04'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n40',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n01', 'n05'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n83',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n78',
                'class_size': 2,
                'covers': ['n02', 'n05'],
                'id': 'n14',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n78',
                'order': 6,
                'record': 'magnetic-double/C6-C3#',
                'symbol': 'C_6(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 8,
                'covers': ['n03', 'n05'],
                'id': 'n15',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n50',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 8,
                'covers': ['n04', 'n05'],
                'id': 'n16',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n51',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n06'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n83',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n09',
                'class_size': 6,
                'covers': ['n06', 'n07'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n58',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n09',
                'class_size': 6,
                'covers': ['n06', 'n08'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n60',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n06', 'n09', 'n10'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n83',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n21',
                'class_size': 12,
                'covers': ['n07', 'n09', 'n11'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n39',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n22',
                'class_size': 12,
                'covers': ['n08', 'n09', 'n12'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n40',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n06'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': True,
                'normalizer': 'n83',
                'order': 8,
                'record': 'magnetic-double/2C4-C2#',
                'symbol': '2C_4(C_2)'
            },
            {
                'centralizer': 'n09',
                'class_size': 6,
                'covers': ['n06', 'n11'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n58',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n09',
                'class_size': 12,
                'covers': ['n07', 'n10', 'n11'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n39',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n09',
                'class_size': 6,
                'covers': ['n06', 'n12'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n60',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n09',
                'class_size': 12,
                'covers': ['n08', 'n10', 'n12'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n40',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n06', 'n13'],
                'id': 'n28',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n83',
                'order': 12,
                'record': 'double/2C6#',
                'symbol': '2C_6'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n07', 'n13'],
                'id': 'n29',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n68',
                'order': 12,
                'record': 'double/2D3#',
                'symbol': '2D_3'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n08', 'n13'],
                'id': 'n30',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n69',
                'order': 12,
                'record': 'double/2C3v#',
                'symbol': '2C_3v'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n09', 'n13'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n83',
                'order': 12,
                'record': 'magnetic-double/2C3-1p#',
                'symbol': "2C_31'"
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n10', 'n13', 'n14'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n83',
                'order': 12,
                'record': 'magnetic-double/2C6-C3#',
                'symbol': '2C_6(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n11', 'n13', 'n15'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n68',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n12', 'n13', 'n16'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n69',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n17', 'n18'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n75',
                'order': 16,
                'record': 'double/2D4#',
                'symbol': '2D_4'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n17'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n83',
                'order': 16,
                'record': 'double/2S8#',
                'symbol': '2S_8'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n17', 'n19'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n75',
                'order': 16,
                'record': 'double/2C4v#',
                'symbol': '2C_4v'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n17', 'n20', 'n23'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n83',
                'order': 16,
                'record': 'magnetic-double/2C4-1p#',
                'symbol': "2C_41'"
            },
            {
                'centralizer': 'n09',
                'class_size': 6,
                'covers': ['n18', 'n20', 'n21', 'n24', 'n25'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n31',
                'normal': False,
                'normalizer': 'n58',
                'order': 16,
                'record': 'magnetic-double/2D2-1p#',
                'symbol': "2D_21'"
            },
            {
                'centralizer': 'n09',
                'class_size': 6,
                'covers': ['n19', 'n20', 'n22', 'n26', 'n27'],
                'id': 'n40',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n60',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n17', 'n24'],
                'id': 'n41',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n75',
                'order': 16,
                'record': 'magnetic-double/2D4-C4#',
                'symbol': '2D_4(C_4)'
            },
            {
                'centralizer': 'n09',
                'class_size': 6,
                'covers': ['n18', 'n23', 'n24'],
                'id': 'n42',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': False,
                'normalizer': 'n58',
                'order': 16,
                'record': 'magnetic-double/2D4-D2#',
                'symbol': '2D_4(D_2)'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n17'],
                'id': 'n43',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n83',
                'order': 16,
                'record': 'magnetic-double/2S8-C4#',
                'symbol': '2S_8(C_4)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n17', 'n26'],
                'id': 'n44',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': False,
                'normalizer': 'n75',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            },
            {
                'centralizer': 'n09',
                'class_size': 6,
                'covers': ['n19', 'n23', 'n26'],
                'id': 'n45',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': False,
                'normalizer': 'n60',
                'order': 16,
                'record': 'magnetic-double/2C4v-C2v#',
                'symbol': '2C_4v(C_2v)'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n17', 'n28'],
                'id': 'n46',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n38',
                'normal': True,
                'normalizer': 'n83',
                'order': 24,
                'record': 'double/2C12#',
                'symbol': '2C_12'
            },
            {
                'centralizer': 'n09',
                'class_size': 2,
                'covers': ['n18', 'n28', 'n29'],
                'id': 'n47',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n39',
                'normal': False,
                'normalizer': 'n77',
                'order': 24,
                'record': 'double/2D6#',
                'symbol': '2D_6'
            },
            {
                'centralizer': 'n09',
                'class_size': 2,
                'covers': ['n19', 'n28', 'n30'],
                'id': 'n48',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n79',
                'order': 24,
                'record': 'double/2C6v#',
                'symbol': '2C_6v'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n20', 'n28', 'n31', 'n32'],
                'id': 'n49',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n41',
                'normal': True,
                'normalizer': 'n83',
                'order': 24,
                'record': 'magnetic-double/2C6-1p#',
                'symbol': "2C_61'"
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n21', 'n29', 'n31', 'n33'],
                'id': 'n50',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n42',
                'normal': False,
                'normalizer': 'n68',
                'order': 24,
                'record': 'magnetic-double/2D3-1p#',
                'symbol': "2D_31'"
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n22', 'n30', 'n31', 'n34'],
                'id': 'n51',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n69',
                'order': 24,
                'record': 'magnetic-double/2C3v-1p#',
                'symbol': "2C_3v1'"
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n23', 'n28'],
                'id': 'n52',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n44',
                'normal': True,
                'normalizer': 'n83',
                'order': 24,
                'record': 'magnetic-double/2C12-C6#',
                'symbol': '2C_12(C_6)'
            },
            {
                'centralizer': 'n09',
                'class_size': 2,
                'covers': ['n24', 'n28', 'n33'],
                'id': 'n53',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n77',
                'order': 24,
                'record': 'magnetic-double/2D6-C6#',
                'symbol': '2D_6(C_6)'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n25', 'n29', 'n32', 'n33'],
                'id': 'n54',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': False,
                'normalizer': 'n68',
                'order': 24,
                'record': 'magnetic-double/2D6-D3#',
                'symbol': '2D_6(D_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 2,
                'covers': ['n26', 'n28', 'n34'],
                'id': 'n55',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n47',
                'normal': False,
                'normalizer': 'n79',
                'order': 24,
                'record': 'magnetic-double/2C6v-C6#',
                'symbol': '2C_6v(C_6)'
            },
            {
                'centralizer': 'n09',
                'class_size': 4,
                'covers': ['n27', 'n30', 'n32', 'n34'],
                'id': 'n56',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n48',
                'normal': False,
                'normalizer': 'n69',
                'order': 24,
                'record': 'magnetic-double/2C6v-C3v#',
                'symbol': '2C_6v(C_3v)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n35', 'n36', 'n37'],
                'id': 'n57',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n49',
                'normal': False,
                'normalizer': 'n75',
                'order': 32,
                'record': 'double/2D4d#',
                'symbol': '2D_4d'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n35', 'n38', 'n39', 'n41', 'n42'],
                'id': 'n58',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n50',
                'normal': False,
                'normalizer': 'n75',
                'order': 32,
                'record': 'magnetic-double/2D4-1p#',
                'symbol': "2D_41'"
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n36', 'n38', 'n43'],
                'id': 'n59',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n51',
                'normal': True,
                'normalizer': 'n83',
                'order': 32,
                'record': 'magnetic-double/2S8-1p#',
                'symbol': "2S_81'"
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n37', 'n38', 'n40', 'n44', 'n45'],
                'id': 'n60',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n52',
                'normal': False,
                'normalizer': 'n75',
                'order': 32,
                'record': 'magnetic-double/2C4v-1p#',
                'symbol': "2C_4v1'"
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n35', 'n43', 'n44'],
                'id': 'n61',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n53',
                'normal': False,
                'normalizer': 'n75',
                'order': 32,
                'record': 'magnetic-double/2D4d-D4#',
                'symbol': '2D_4d(D_4)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n36', 'n41', 'n44'],
                'id': 'n62',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n54',
                'normal': False,
                'normalizer': 'n75',
                'order': 32,
                'record': 'magnetic-double/2D4d-S8#',
                'symbol': '2D_4d(S_8)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n37', 'n41', 'n43'],
                'id': 'n63',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n55',
                'normal': False,
                'normalizer': 'n75',
                'order': 32,
                'record': 'magnetic-double/2D4d-C4v#',
                'symbol': '2D_4d(C_4v)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n35', 'n46', 'n47'],
                'id': 'n64',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n56',
                'normal': True,
                'normalizer': 'n83',
                'order': 48,
                'record': 'double/2D12#',
                'symbol': '2D_12'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n36', 'n46'],
                'id': 'n65',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n57',
                'normal': True,
                'normalizer': 'n83',
                'order': 48,
                'record': 'double/2S24#',
                'symbol': '2S_24'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n37', 'n46', 'n48'],
                'id': 'n66',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n58',
                'normal': True,
                'normalizer': 'n83',
                'order': 48,
                'record': 'double/2C12v#',
                'symbol': '2C_12v'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n38', 'n46', 'n49', 'n52'],
                'id': 'n67',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n59',
                'normal': True,
                'normalizer': 'n83',
                'order': 48,
                'record': 'magnetic-double/2C12-1p#',
                'symbol': "2C_121'"
            },
            {
                'centralizer': 'n09',
                'class_size': 2,
                'covers': ['n39', 'n47', 'n49', 'n50', 'n53', 'n54'],
                'id': 'n68',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n60',
                'normal': False,
                'normalizer': 'n77',
                'order': 48,
                'record': 'magnetic-double/2D6-1p#',
                'symbol': "2D_61'"
            },
            {
                'centralizer': 'n09',
                'class_size': 2,
                'covers': ['n40', 'n48', 'n49', 'n51', 'n55', 'n56'],
                'id': 'n69',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n61',
                'normal': False,
                'normalizer': 'n79',
                'order': 48,
                'record': 'magnetic-double/2C6v-1p#',
                'symbol': "2C_6v1'"
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n41', 'n46', 'n53'],
                'id': 'n70',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n62',
                'normal': True,
                'normalizer': 'n83',
                'order': 48,
                'record': 'magnetic-double/2D12-C12#',
                'symbol': '2D_12(C_12)'
            },
            {
                'centralizer': 'n09',
                'class_size': 2,
                'covers': ['n42', 'n47', 'n52', 'n53'],
                'id': 'n71',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n63',
                'normal': False,
                'normalizer': 'n77',
                'order': 48,
                'record': 'magnetic-double/2D12-D6#',
                'symbol': '2D_12(D_6)'
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n43', 'n46'],
                'id': 'n72',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n64',
                'normal': True,
                'normalizer': 'n83',
                'order': 48,
                'record': 'magnetic-double/2S24-C12#',
                'symbol': '2S_24(C_12)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n44', 'n46', 'n55'],
                'id': 'n73',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n65',
                'normal': True,
                'normalizer': 'n83',
                'order': 48,
                'record': 'magnetic-double/2C12v-C12#',
                'symbol': '2C_12v(C_12)'
            },
            {
                'centralizer': 'n09',
                'class_size': 2,
                'covers': ['n45', 'n48', 'n52', 'n55'],
                'id': 'n74',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n66',
                'normal': False,
                'normalizer': 'n79',
                'order': 48,
                'record': 'magnetic-double/2C12v-C6v#',
                'symbol': '2C_12v(C_6v)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n57', 'n58', 'n59', 'n60', 'n61', 'n62', 'n63'],
                'id': 'n75',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n67',
                'normal': False,
                'normalizer': 'n75',
                'order': 64,
                'record': 'magnetic-double/2D4d-1p#',
                'symbol': "2D_4d1'"
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n57', 'n64', 'n65', 'n66'],
                'id': 'n76',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n68',
                'normal': True,
                'normalizer': 'n83',
                'order': 96,
                'record': 'double/2D12d#',
                'symbol': '2D_12d'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n58', 'n64', 'n67', 'n68', 'n70', 'n71'],
                'id': 'n77',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n69',
                'normal': True,
                'normalizer': 'n83',
                'order': 96,
                'record': 'magnetic-double/2D12-1p#',
                'symbol': "2D_121'"
            },
            {
                'centralizer': 'n78',
                'class_size': 1,
                'covers': ['n59', 'n65', 'n67', 'n72'],
                'id': 'n78',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n70',
                'normal': True,
                'normalizer': 'n83',
                'order': 96,
                'record': 'magnetic-double/2S24-1p#',
                'symbol': "2S_241'"
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n60', 'n66', 'n67', 'n69', 'n73', 'n74'],
                'id': 'n79',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n71',
                'normal': True,
                'normalizer': 'n83',
                'order': 96,
                'record': 'magnetic-double/2C12v-1p#',
                'symbol': "2C_12v1'"
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n61', 'n64', 'n72', 'n73'],
                'id': 'n80',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n72',
                'normal': True,
                'normalizer': 'n83',
                'order': 96,
                'record': 'magnetic-double/2D12d-D12#',
                'symbol': '2D_12d(D_12)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n62', 'n65', 'n70', 'n73'],
                'id': 'n81',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n73',
                'normal': True,
                'normalizer': 'n83',
                'order': 96,
                'record': 'magnetic-double/2D12d-S24#',
                'symbol': '2D_12d(S_24)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n63', 'n66', 'n70', 'n72'],
                'id': 'n82',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n74',
                'normal': True,
                'normalizer': 'n83',
                'order': 96,
                'record': 'magnetic-double/2D12d-C12v#',
                'symbol': '2D_12d(C_12v)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n75', 'n76', 'n77', 'n78', 'n79', 'n80', 'n81', 'n82'],
                'id': 'n83',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n75',
                'normal': True,
                'normalizer': 'n83',
                'order': 192,
                'record': 'magnetic-double/2D12d-1p#',
                'symbol': "2D_12d1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E11', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E3h',
            'symmetrized_cube': [
                {'corepresentation': 'E3h', 'multiplicity': 1},
                {'corepresentation': 'E9h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E9', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E5h',
            'symmetrized_cube': [
                {'corepresentation': 'E5h', 'multiplicity': 1},
                {'corepresentation': 'E15h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E7', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E7h',
            'symmetrized_cube': [
                {'corepresentation': 'E7h', 'multiplicity': 1},
                {'corepresentation': 'E21h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E5', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E9h',
            'symmetrized_cube': [
                {'corepresentation': 'E9h', 'multiplicity': 1},
                {'corepresentation': 'E21h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E3', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E11h',
            'symmetrized_cube': [
                {'corepresentation': 'E11h', 'multiplicity': 1},
                {'corepresentation': 'E15h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E1', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E13h',
            'symmetrized_cube': [
                {'corepresentation': 'E9h', 'multiplicity': 1},
                {'corepresentation': 'E13h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E1', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E15h',
            'symmetrized_cube': [
                {'corepresentation': 'E3h', 'multiplicity': 1},
                {'corepresentation': 'E15h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E3', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E17h',
            'symmetrized_cube': [
                {'corepresentation': 'E3h', 'multiplicity': 1},
                {'corepresentation': 'E17h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E5', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E19h',
            'symmetrized_cube': [
                {'corepresentation': 'E9h', 'multiplicity': 1},
                {'corepresentation': 'E19h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E7', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E21h',
            'symmetrized_cube': [
                {'corepresentation': 'E15h', 'multiplicity': 1},
                {'corepresentation': 'E21h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E9', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E23h',
            'symmetrized_cube': [
                {'corepresentation': 'E21h', 'multiplicity': 1},
                {'corepresentation': 'E23h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E11', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2D12d#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D12d-1p#/corepresentations',
    'vector_products': 'magnetic/D12d-1p#/fusion',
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
            'level': 'E1h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2]
                }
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
            'level': 'E3h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1]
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
            'level': 'E5h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]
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
            'level': 'E7h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E9h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 0, '2,2': 6, '3,1': 5},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 4, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E11h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 0, '2,2': 6, '3,1': 5},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 4, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 4, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E13h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E15h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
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
            'level': 'E17h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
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
            'level': 'E19h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]
                }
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
            'level': 'E21h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1]
                }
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
            'level': 'E23h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2]
                }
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
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2]
                }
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
                    'denominator': [2, 2, 24],
                    'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2]
                },
                'axial_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [2, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 24],
                    'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 24],
                    'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 3, 0, 4, 0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                }
            }
        }
    ]
}
