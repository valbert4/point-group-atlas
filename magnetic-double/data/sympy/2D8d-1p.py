# 2D8d-1p (2D_8d1'): data/json/2D8d-1p.json as a Python dict of SymPy values.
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
            'class': 'C8',
            'element_order': 16,
            'inverse_class': 'bC8',
            'power_map': 'bC4'
        },
        {
            'ambivalent': False,
            'class': 'bC8',
            'element_order': 16,
            'inverse_class': 'C8',
            'power_map': 'bC4'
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
            'class': 'C83',
            'element_order': 16,
            'inverse_class': 'bC83',
            'power_map': 'C4'
        },
        {
            'ambivalent': False,
            'class': 'bC83',
            'element_order': 16,
            'inverse_class': 'C83',
            'power_map': 'C4'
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
            'class': 'S16',
            'element_order': 32,
            'inverse_class': 'bS16',
            'power_map': 'C8'
        },
        {
            'ambivalent': False,
            'class': 'bS16',
            'element_order': 32,
            'inverse_class': 'S16',
            'power_map': 'C8'
        },
        {
            'ambivalent': False,
            'class': 'S163',
            'element_order': 32,
            'inverse_class': 'bS163',
            'power_map': 'C83'
        },
        {
            'ambivalent': False,
            'class': 'bS163',
            'element_order': 32,
            'inverse_class': 'S163',
            'power_map': 'C83'
        },
        {
            'ambivalent': False,
            'class': 'S165',
            'element_order': 32,
            'inverse_class': 'bS165',
            'power_map': 'bC83'
        },
        {
            'ambivalent': False,
            'class': 'bS165',
            'element_order': 32,
            'inverse_class': 'S165',
            'power_map': 'bC83'
        },
        {
            'ambivalent': False,
            'class': 'S167',
            'element_order': 32,
            'inverse_class': 'bS167',
            'power_map': 'bC8'
        },
        {
            'ambivalent': False,
            'class': 'bS167',
            'element_order': 32,
            'inverse_class': 'S167',
            'power_map': 'bC8'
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
            'E1h',
            'E3h',
            'E5h',
            'E7h',
            'E9h',
            'E11h',
            'E13h',
            'E15h'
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/7/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/9/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/10/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/11/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/13/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/32/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/33/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/34/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/35/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/36/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/37/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/38/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/39/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/40/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/41/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/42/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/43/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/44/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/45/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/46/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/47/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/48/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/49/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/50/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/52/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/53/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/54/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/55/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/56/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/57/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/58/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/59/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/60/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/61/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/62/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/63/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/64/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/65/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/66/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/67/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/68/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/69/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/70/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/71/couplings/1',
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
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/72/couplings/1',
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
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/73/couplings/1',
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
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/74/couplings/1',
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
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/75/couplings/1',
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
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/76/couplings/1',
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
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/77/couplings/1',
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
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/78/couplings/1',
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
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/79/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/80/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/81/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/82/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/83/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/84/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/85/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/86/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/87/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/88/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/88/couplings/2',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/89/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/90/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/91/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/92/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/93/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/94/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/95/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/95/couplings/2',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/96/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/96/couplings/2',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/97/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/98/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/99/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/100/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/101/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/101/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/102/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/103/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/103/couplings/2',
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
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/104/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/105/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/106/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/106/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/107/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/108/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/109/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/109/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'B1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/110/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/110/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/111/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/112/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/113/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/114/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/114/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E6',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/115/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/116/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/117/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/118/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/118/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E4',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/119/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/120/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/121/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/121/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/122/couplings/1',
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
                        'pointer': 'double/2D8d#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/123/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D8d#/clebsch_gordan/products/123/couplings/2',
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(7,32)) + Rational(-1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,32)) + Rational(1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,32)) + Rational(-1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,32)) + Rational(1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,32)) + Rational(-1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,32)) + Rational(1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,32)) + Rational(-1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,32)) + Rational(1,1)*exp(2*pi*I*Rational(15,32))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,32)) + Rational(1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,32)) + Rational(-1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,32)) + Rational(1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,32)) + Rational(-1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,32)) + Rational(1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,32)) + Rational(-1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,32)) + Rational(-1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,32)) + Rational(1,1)*exp(2*pi*I*Rational(13,32))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,32)) + Rational(-1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,32)) + Rational(1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,32)) + Rational(-1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,32)) + Rational(1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,32)) + Rational(1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,32)) + Rational(-1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,32)) + Rational(-1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,32)) + Rational(1,1)*exp(2*pi*I*Rational(11,32))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,32)) + Rational(1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,32)) + Rational(-1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,32)) + Rational(-1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,32)) + Rational(1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,32)) + Rational(1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,32)) + Rational(-1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,32)) + Rational(-1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,32)) + Rational(1,1)*exp(2*pi*I*Rational(9,32))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,32)) + Rational(-1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,32)) + Rational(1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,32)) + Rational(1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,32)) + Rational(-1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,32)) + Rational(-1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,32)) + Rational(1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,32)) + Rational(1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,32)) + Rational(-1,1)*exp(2*pi*I*Rational(9,32))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,32)) + Rational(1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,32)) + Rational(-1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,32)) + Rational(1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,32)) + Rational(-1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,32)) + Rational(-1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,32)) + Rational(1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,32)) + Rational(1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,32)) + Rational(-1,1)*exp(2*pi*I*Rational(11,32))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,32)) + Rational(-1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,32)) + Rational(1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,32)) + Rational(-1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,32)) + Rational(1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,32)) + Rational(-1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,32)) + Rational(1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,32)) + Rational(1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,32)) + Rational(-1,1)*exp(2*pi*I*Rational(13,32))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,16)) + Rational(-1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,16)) + Rational(1,1)*exp(2*pi*I*Rational(7,16))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,16)) + Rational(-1,1)*exp(2*pi*I*Rational(5,16))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,16)) + Rational(1,1)*exp(2*pi*I*Rational(5,16))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,32)) + Rational(1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,32)) + Rational(-1,1)*exp(2*pi*I*Rational(9,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,32)) + Rational(1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,32)) + Rational(-1,1)*exp(2*pi*I*Rational(11,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,32)) + Rational(1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,32)) + Rational(-1,1)*exp(2*pi*I*Rational(13,32))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,32)) + Rational(1,1)*exp(2*pi*I*Rational(15,32))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,32)) + Rational(-1,1)*exp(2*pi*I*Rational(15,32))),
                Rational(0,1)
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
            ['C2p'],
            ['S16'],
            ['bS16'],
            ['S163'],
            ['bS163'],
            ['S165'],
            ['bS165'],
            ['S167'],
            ['bS167'],
            ['sd']
        ],
        'rows': [['E1h'], ['E3h'], ['E5h'], ['E7h'], ['E9h'], ['E11h'], ['E13h'], ['E15h']]
    },
    'corepresentations': [
        {
            'N': 'double/2D8d#/clebsch_gordan/products/88/couplings/0',
            'case': 'a',
            'irrep': 'E1h'
        },
        {
            'N': 'double/2D8d#/clebsch_gordan/products/96/couplings/0',
            'case': 'a',
            'irrep': 'E3h'
        },
        {
            'N': 'double/2D8d#/clebsch_gordan/products/103/couplings/0',
            'case': 'a',
            'irrep': 'E5h'
        },
        {
            'N': 'double/2D8d#/clebsch_gordan/products/109/couplings/0',
            'case': 'a',
            'irrep': 'E7h'
        },
        {
            'N': 'double/2D8d#/clebsch_gordan/products/114/couplings/0',
            'case': 'a',
            'irrep': 'E9h'
        },
        {
            'N': 'double/2D8d#/clebsch_gordan/products/118/couplings/0',
            'case': 'a',
            'irrep': 'E11h'
        },
        {
            'N': 'double/2D8d#/clebsch_gordan/products/121/couplings/0',
            'case': 'a',
            'irrep': 'E13h'
        },
        {
            'N': 'double/2D8d#/clebsch_gordan/products/123/couplings/0',
            'case': 'a',
            'irrep': 'E15h'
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
            'E1h',
            'E3h',
            'E5h',
            'E7h',
            'E9h',
            'E11h',
            'E13h',
            'E15h'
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
            {'a': 'B1', 'b': 'E1h', 'terms': [{'corepresentation': 'E15h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E3h', 'terms': [{'corepresentation': 'E13h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E5h', 'terms': [{'corepresentation': 'E11h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E7h', 'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E9h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E11h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E13h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'B1', 'b': 'E15h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E1h', 'terms': [{'corepresentation': 'E15h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E3h', 'terms': [{'corepresentation': 'E13h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E5h', 'terms': [{'corepresentation': 'E11h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E7h', 'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E9h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E11h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E13h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'B2', 'b': 'E15h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {
                'a': 'E1',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E15h',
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
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E15h',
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
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5',
                'b': 'E15h',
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
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E6',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E15h',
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
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E5', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E6', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'B1', 'multiplicity': 1},
                    {'corepresentation': 'B2', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E5', 'multiplicity': 1},
                    {'corepresentation': 'E6', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E3', 'multiplicity': 1},
                    {'corepresentation': 'E4', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E6', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E3', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E4', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E5', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E2', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E7', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D8d#',
        'abstract_type': 'Q_64 : Z_2',
        'centralizer': {'normalizer_index': 32, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D8d-1p#',
        'gap_smallgroup_id': [128, 994],
        'hermann_mauguin': "^d-162m1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "2D_16h1'"},
        'symbol': "2D_8d1'",
        'symmetry_number': 'rotation/D8d#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 32},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 34}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 68,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [17, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2D8d#/invariants/binary',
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
                            'degree': 32
                        }
                    ],
                    'irrep': 'A2',
                    'module': 'double/2D8d#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 16},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 18}
                    ],
                    'irrep': 'B1',
                    'module': 'double/2D8d#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 16
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 18
                        }
                    ],
                    'irrep': 'B2',
                    'module': 'double/2D8d#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': 'double/2D8d#/invariants/molien',
        'two_vectors': 'magnetic/D8d-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D8d-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D8d-1p.json.gz',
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
                        {'corepresentation': 'E7', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2]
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
                        {'corepresentation': 'E5', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 16], 'numerator': [0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1]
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
                    'electric': {'denominator': [2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1]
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
                    'electric': {'denominator': [2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1]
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
                    'electric': {'denominator': [2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1]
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
                    'electric': {'denominator': [2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1]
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
                        {'corepresentation': 'E5', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {'denominator': [2, 16], 'numerator': [0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1]},
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1]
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
                        {'corepresentation': 'E7', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2]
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
                        {'corepresentation': 'E7', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 1, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2]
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
                        {'corepresentation': 'E7', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2', 'multiplicity': 2},
                        {'corepresentation': 'E2', 'multiplicity': 1},
                        {'corepresentation': 'E5', 'multiplicity': 1},
                        {'corepresentation': 'E7', 'multiplicity': 2}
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
                        'denominator': [2, 16],
                        'numerator': [2, 0, 2, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 1, 0, 1]
                    },
                    'electric-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 1, 0, 1, 0, 0, 1, 0, 3, 0, 2, 0, 0, 0, 0, 2, 0, 2]
                    },
                    'magnetic': {
                        'denominator': [2, 16],
                        'numerator': [0, 4, 0, 2, 0, 0, 2, 0, 4, 0, 3, 0, 1, 1, 0, 3]
                    },
                    'magnetic-toroidal': {
                        'denominator': [2, 16],
                        'numerator': [0, 0, 3, 0, 1, 1, 0, 3, 0, 4, 0, 2, 0, 0, 2, 0, 4]
                    }
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2D8d#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {'E11h': 0, 'E13h': 0, 'E15h': 0, 'E1h': 1, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
            {'E11h': 0, 'E13h': 0, 'E15h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 0, 'E7h': 0, 'E9h': 0},
            {'E11h': 0, 'E13h': 0, 'E15h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 0, 'E9h': 0},
            {'E11h': 0, 'E13h': 0, 'E15h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 0},
            {'E11h': 0, 'E13h': 0, 'E15h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
            {'E11h': 1, 'E13h': 0, 'E15h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1},
            {'E11h': 1, 'E13h': 1, 'E15h': 0, 'E1h': 1, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1}
        ],
        'twoJ_max': 13,
        'u': [
            {'E11h': 0, 'E13h': 0, 'E15h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
            {'E11h': 0, 'E13h': 1, 'E15h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
            {'E11h': 1, 'E13h': 1, 'E15h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 0},
            {'E11h': 1, 'E13h': 1, 'E15h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 0, 'E9h': 1},
            {'E11h': 1, 'E13h': 1, 'E15h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 0, 'E7h': 1, 'E9h': 1},
            {'E11h': 1, 'E13h': 1, 'E15h': 1, 'E1h': 0, 'E3h': 0, 'E5h': 1, 'E7h': 1, 'E9h': 1},
            {'E11h': 1, 'E13h': 1, 'E15h': 1, 'E1h': 0, 'E3h': 1, 'E5h': 1, 'E7h': 1, 'E9h': 1}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D8d-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n52',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n52',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n52',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n52',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n47',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n47',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n16',
                'class_size': 16,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n16',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n17',
                'class_size': 16,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n17',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n52',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n16',
                'class_size': 8,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n27',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n17',
                'class_size': 8,
                'covers': ['n01'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n28',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n52',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n52',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n52',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n16',
                'class_size': 8,
                'covers': ['n01', 'n03'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n27',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n17',
                'class_size': 8,
                'covers': ['n01', 'n04'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n28',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n05'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n52',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n08',
                'class_size': 4,
                'covers': ['n05', 'n06'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n38',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n08',
                'class_size': 4,
                'covers': ['n05', 'n07'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n39',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n05', 'n08', 'n09'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n52',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n16',
                'class_size': 8,
                'covers': ['n06', 'n08', 'n10'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n27',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n17',
                'class_size': 8,
                'covers': ['n07', 'n08', 'n11'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n28',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n05'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n52',
                'order': 8,
                'record': 'magnetic-double/2C4-C2#',
                'symbol': '2C_4(C_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 4,
                'covers': ['n05', 'n10'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n38',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 8,
                'covers': ['n06', 'n09', 'n10'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n27',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 4,
                'covers': ['n05', 'n11'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n39',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 8,
                'covers': ['n07', 'n09', 'n11'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n28',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n12'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n52',
                'order': 16,
                'record': 'double/2C8#',
                'symbol': '2C_8'
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n12', 'n13'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n46',
                'order': 16,
                'record': 'double/2D4#',
                'symbol': '2D_4'
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n12', 'n14'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n48',
                'order': 16,
                'record': 'double/2C4v#',
                'symbol': '2C_4v'
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n12', 'n15', 'n18'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n52',
                'order': 16,
                'record': 'magnetic-double/2C4-1p#',
                'symbol': "2C_41'"
            },
            {
                'centralizer': 'n08',
                'class_size': 4,
                'covers': ['n13', 'n15', 'n16', 'n19', 'n20'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n38',
                'order': 16,
                'record': 'magnetic-double/2D2-1p#',
                'symbol': "2D_21'"
            },
            {
                'centralizer': 'n08',
                'class_size': 4,
                'covers': ['n14', 'n15', 'n17', 'n21', 'n22'],
                'id': 'n28',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n39',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n12'],
                'id': 'n29',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n52',
                'order': 16,
                'record': 'magnetic-double/2C8-C4#',
                'symbol': '2C_8(C_4)'
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n12', 'n19'],
                'id': 'n30',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n46',
                'order': 16,
                'record': 'magnetic-double/2D4-C4#',
                'symbol': '2D_4(C_4)'
            },
            {
                'centralizer': 'n08',
                'class_size': 4,
                'covers': ['n13', 'n18', 'n19'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n38',
                'order': 16,
                'record': 'magnetic-double/2D4-D2#',
                'symbol': '2D_4(D_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n12', 'n21'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n48',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            },
            {
                'centralizer': 'n08',
                'class_size': 4,
                'covers': ['n14', 'n18', 'n21'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n39',
                'order': 16,
                'record': 'magnetic-double/2C4v-C2v#',
                'symbol': '2C_4v(C_2v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n23', 'n24'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n52',
                'order': 32,
                'record': 'double/2D8#',
                'symbol': '2D_8'
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n23'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n52',
                'order': 32,
                'record': 'double/2S16#',
                'symbol': '2S_16'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n23', 'n25'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n52',
                'order': 32,
                'record': 'double/2C8v#',
                'symbol': '2C_8v'
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n23', 'n26', 'n29'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n33',
                'normal': True,
                'normalizer': 'n52',
                'order': 32,
                'record': 'magnetic-double/2C8-1p#',
                'symbol': "2C_81'"
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n24', 'n26', 'n27', 'n30', 'n31'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n34',
                'normal': False,
                'normalizer': 'n46',
                'order': 32,
                'record': 'magnetic-double/2D4-1p#',
                'symbol': "2D_41'"
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n25', 'n26', 'n28', 'n32', 'n33'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n35',
                'normal': False,
                'normalizer': 'n48',
                'order': 32,
                'record': 'magnetic-double/2C4v-1p#',
                'symbol': "2C_4v1'"
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n23', 'n30'],
                'id': 'n40',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n52',
                'order': 32,
                'record': 'magnetic-double/2D8-C8#',
                'symbol': '2D_8(C_8)'
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n24', 'n29', 'n30'],
                'id': 'n41',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': False,
                'normalizer': 'n46',
                'order': 32,
                'record': 'magnetic-double/2D8-D4#',
                'symbol': '2D_8(D_4)'
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n23'],
                'id': 'n42',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n38',
                'normal': True,
                'normalizer': 'n52',
                'order': 32,
                'record': 'magnetic-double/2S16-C8#',
                'symbol': '2S_16(C_8)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n23', 'n32'],
                'id': 'n43',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n39',
                'normal': True,
                'normalizer': 'n52',
                'order': 32,
                'record': 'magnetic-double/2C8v-C8#',
                'symbol': '2C_8v(C_8)'
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n25', 'n29', 'n32'],
                'id': 'n44',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n48',
                'order': 32,
                'record': 'magnetic-double/2C8v-C4v#',
                'symbol': '2C_8v(C_4v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n34', 'n35', 'n36'],
                'id': 'n45',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n41',
                'normal': True,
                'normalizer': 'n52',
                'order': 64,
                'record': 'double/2D8d#',
                'symbol': '2D_8d'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n34', 'n37', 'n38', 'n40', 'n41'],
                'id': 'n46',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n42',
                'normal': True,
                'normalizer': 'n52',
                'order': 64,
                'record': 'magnetic-double/2D8-1p#',
                'symbol': "2D_81'"
            },
            {
                'centralizer': 'n47',
                'class_size': 1,
                'covers': ['n35', 'n37', 'n42'],
                'id': 'n47',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n43',
                'normal': True,
                'normalizer': 'n52',
                'order': 64,
                'record': 'magnetic-double/2S16-1p#',
                'symbol': "2S_161'"
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n36', 'n37', 'n39', 'n43', 'n44'],
                'id': 'n48',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n44',
                'normal': True,
                'normalizer': 'n52',
                'order': 64,
                'record': 'magnetic-double/2C8v-1p#',
                'symbol': "2C_8v1'"
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n34', 'n42', 'n43'],
                'id': 'n49',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': True,
                'normalizer': 'n52',
                'order': 64,
                'record': 'magnetic-double/2D8d-D8#',
                'symbol': '2D_8d(D_8)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n35', 'n40', 'n43'],
                'id': 'n50',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': True,
                'normalizer': 'n52',
                'order': 64,
                'record': 'magnetic-double/2D8d-S16#',
                'symbol': '2D_8d(S_16)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n36', 'n40', 'n42'],
                'id': 'n51',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n47',
                'normal': True,
                'normalizer': 'n52',
                'order': 64,
                'record': 'magnetic-double/2D8d-C8v#',
                'symbol': '2D_8d(C_8v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n45', 'n46', 'n47', 'n48', 'n49', 'n50', 'n51'],
                'id': 'n52',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n48',
                'normal': True,
                'normalizer': 'n52',
                'order': 128,
                'record': 'magnetic-double/2D8d-1p#',
                'symbol': "2D_8d1'"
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
                {'corepresentation': 'E7', 'multiplicity': 1}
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
                {'corepresentation': 'E5', 'multiplicity': 1}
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
                {'corepresentation': 'E3', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E7h',
            'symmetrized_cube': [
                {'corepresentation': 'E7h', 'multiplicity': 1},
                {'corepresentation': 'E11h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E1', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E9h',
            'symmetrized_cube': [
                {'corepresentation': 'E5h', 'multiplicity': 1},
                {'corepresentation': 'E9h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E1', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E11h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E11h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E3', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E13h',
            'symmetrized_cube': [
                {'corepresentation': 'E7h', 'multiplicity': 1},
                {'corepresentation': 'E13h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E5', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E15h',
            'symmetrized_cube': [
                {'corepresentation': 'E13h', 'multiplicity': 1},
                {'corepresentation': 'E15h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E7', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2D8d#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D8d-1p#/corepresentations',
    'vector_products': 'magnetic/D8d-1p#/fusion',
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
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 0, 2]}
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
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1]}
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
            'level': 'E5h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 16], 'numerator': [1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]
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
            'level': 'E7h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 16], 'numerator': [1, 1, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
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
            'level': 'E9h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 16], 'numerator': [1, 1, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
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
            'level': 'E11h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 16], 'numerator': [1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]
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
            'level': 'E13h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1]}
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
            'level': 'E15h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 0, 2]}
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
                    'denominator': [2, 2, 16],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 16], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 0, 2]}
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
                    'denominator': [2, 2, 16],
                    'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2]
                },
                'axial_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [2, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 1]
                },
                'polar_even': {
                    'denominator': [2, 2, 16],
                    'numerator': [2, 0, 2, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 1, 0, 1]
                },
                'polar_odd': {
                    'denominator': [2, 2, 16],
                    'numerator': [2, 0, 2, 0, 0, 1, 0, 3, 0, 4, 0, 2, 0, 0, 1, 0, 1]
                }
            }
        }
    ]
}
