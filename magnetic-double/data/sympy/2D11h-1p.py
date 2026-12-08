# 2D11h-1p (2D_11h1'): data/json/2D11h-1p.json as a Python dict of SymPy values.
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
            'class': 'C11',
            'element_order': 44,
            'inverse_class': 'bC11',
            'power_map': 'bC112'
        },
        {
            'ambivalent': False,
            'class': 'bC11',
            'element_order': 44,
            'inverse_class': 'C11',
            'power_map': 'bC112'
        },
        {
            'ambivalent': False,
            'class': 'C112',
            'element_order': 44,
            'inverse_class': 'bC112',
            'power_map': 'bC114'
        },
        {
            'ambivalent': False,
            'class': 'bC112',
            'element_order': 44,
            'inverse_class': 'C112',
            'power_map': 'bC114'
        },
        {
            'ambivalent': False,
            'class': 'C113',
            'element_order': 44,
            'inverse_class': 'bC113',
            'power_map': 'C115'
        },
        {
            'ambivalent': False,
            'class': 'bC113',
            'element_order': 44,
            'inverse_class': 'C113',
            'power_map': 'C115'
        },
        {
            'ambivalent': False,
            'class': 'C114',
            'element_order': 44,
            'inverse_class': 'bC114',
            'power_map': 'C113'
        },
        {
            'ambivalent': False,
            'class': 'bC114',
            'element_order': 44,
            'inverse_class': 'C114',
            'power_map': 'C113'
        },
        {
            'ambivalent': False,
            'class': 'C115',
            'element_order': 44,
            'inverse_class': 'bC115',
            'power_map': 'C11'
        },
        {
            'ambivalent': False,
            'class': 'bC115',
            'element_order': 44,
            'inverse_class': 'C115',
            'power_map': 'C11'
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
            'class': 'sh',
            'element_order': 2,
            'inverse_class': 'sh',
            'power_map': 'E'
        },
        {
            'ambivalent': False,
            'class': 'S11',
            'element_order': 22,
            'inverse_class': 'bS11',
            'power_map': 'C112'
        },
        {
            'ambivalent': False,
            'class': 'bS11',
            'element_order': 22,
            'inverse_class': 'S11',
            'power_map': 'C112'
        },
        {
            'ambivalent': False,
            'class': 'S119',
            'element_order': 22,
            'inverse_class': 'bS119',
            'power_map': 'C114'
        },
        {
            'ambivalent': False,
            'class': 'bS119',
            'element_order': 22,
            'inverse_class': 'S119',
            'power_map': 'C114'
        },
        {
            'ambivalent': False,
            'class': 'S113',
            'element_order': 22,
            'inverse_class': 'bS113',
            'power_map': 'bC115'
        },
        {
            'ambivalent': False,
            'class': 'bS113',
            'element_order': 22,
            'inverse_class': 'S113',
            'power_map': 'bC115'
        },
        {
            'ambivalent': False,
            'class': 'S117',
            'element_order': 22,
            'inverse_class': 'bS117',
            'power_map': 'bC113'
        },
        {
            'ambivalent': False,
            'class': 'bS117',
            'element_order': 22,
            'inverse_class': 'S117',
            'power_map': 'bC113'
        },
        {
            'ambivalent': False,
            'class': 'S115',
            'element_order': 22,
            'inverse_class': 'bS115',
            'power_map': 'bC11'
        },
        {
            'ambivalent': False,
            'class': 'bS115',
            'element_order': 22,
            'inverse_class': 'S115',
            'power_map': 'bC11'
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
            'A1p',
            'A2p',
            'E1p',
            'E2p',
            'E3p',
            'E4p',
            'E5p',
            'A1pp',
            'A2pp',
            'E1pp',
            'E2pp',
            'E3pp',
            'E4pp',
            'E5pp',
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
            'E21h'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'A1p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/22/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/23/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/24/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/25/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/26/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/27/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/28/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/29/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/30/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/31/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/32/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/33/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/34/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/35/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/36/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/37/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/38/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/39/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/40/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/41/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/42/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/43/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/44/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/45/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/46/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/47/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/48/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/49/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/50/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/52/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/53/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/54/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/55/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/56/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/57/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/59/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/60/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/61/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/62/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/63/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/64/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/65/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/66/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/67/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/68/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/69/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/70/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/71/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/72/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/73/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/74/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/75/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/76/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/99/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/100/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/101/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/102/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/103/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/104/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/105/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/106/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/107/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/108/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/109/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/110/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/111/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/112/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/113/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/114/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/115/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/116/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/117/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/118/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/119/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/120/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/121/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/122/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/123/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/124/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/125/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/126/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/127/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/128/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/129/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/130/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/131/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/132/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/133/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/134/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/135/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/136/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/136/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/137/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/137/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/138/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/138/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/139/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/139/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/140/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/140/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/141/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/142/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/142/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/143/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/143/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/144/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/145/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/146/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/147/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/148/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/149/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E21h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/149/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E19h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/150/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E7h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E17h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/151/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E9h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E15h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/152/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E11h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E13h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/153/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/154/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/154/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/155/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/155/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/156/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/157/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/158/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/159/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/160/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/161/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/162/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/163/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/164/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/164/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/165/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/165/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/166/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/167/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/167/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/168/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/168/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/169/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/170/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/171/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/171/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/172/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/172/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/173/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/173/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/173/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/174/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/174/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/175/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/175/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/175/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/176/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/176/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/177/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/177/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/178/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/178/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/179/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/179/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/180/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/180/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/181/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/181/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/181/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/182/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/182/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/183/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/183/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/184/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/184/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/184/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/185/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/185/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/186/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/186/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/187/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/187/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/188/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/188/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/188/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/189/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/189/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/190/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/190/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E7h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/191/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/191/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E9h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/192/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/192/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/192/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/193/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/193/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/194/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/194/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/194/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/195/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/195/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/196/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/196/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/197/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/197/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E9h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/198/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/198/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E11h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/199/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/199/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/199/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/199/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/200/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/200/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/201/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/201/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/202/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/202/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/203/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/203/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E11h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/204/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/204/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E13h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/205/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/205/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/205/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/206/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/206/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/207/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/207/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/208/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/208/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E13h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/209/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/209/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15h',
                'b': 'E15h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/210/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/210/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/210/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/211/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/211/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/212/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/212/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E15h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/213/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/213/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17h',
                'b': 'E17h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/214/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/214/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/214/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/215/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/215/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E17h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/216/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/216/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19h',
                'b': 'E19h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/217/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/217/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/217/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E19h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/218/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/218/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E21h',
                'b': 'E21h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/219/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/219/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D11h#/clebsch_gordan/products/219/couplings/2',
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
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                Rational(0,1),
                Rational(0,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                Rational(0,1),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                Rational(0,1)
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
            ['C2'],
            ['sh'],
            ['S11'],
            ['bS11'],
            ['S119'],
            ['bS119'],
            ['S113'],
            ['bS113'],
            ['S117'],
            ['bS117'],
            ['S115'],
            ['bS115'],
            ['sv']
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
            ['E21h']
        ]
    },
    'corepresentations': [
        {
            'N': 'double/2D11h#/clebsch_gordan/products/154/couplings/0',
            'case': 'a',
            'irrep': 'E1h'
        },
        {
            'N': 'double/2D11h#/clebsch_gordan/products/165/couplings/0',
            'case': 'a',
            'irrep': 'E3h'
        },
        {
            'N': 'double/2D11h#/clebsch_gordan/products/175/couplings/0',
            'case': 'a',
            'irrep': 'E5h'
        },
        {
            'N': 'double/2D11h#/clebsch_gordan/products/184/couplings/0',
            'case': 'a',
            'irrep': 'E7h'
        },
        {
            'N': 'double/2D11h#/clebsch_gordan/products/192/couplings/0',
            'case': 'a',
            'irrep': 'E9h'
        },
        {
            'N': 'double/2D11h#/clebsch_gordan/products/199/couplings/0',
            'case': 'a',
            'irrep': 'E11h'
        },
        {
            'N': 'double/2D11h#/clebsch_gordan/products/205/couplings/0',
            'case': 'a',
            'irrep': 'E13h'
        },
        {
            'N': 'double/2D11h#/clebsch_gordan/products/210/couplings/0',
            'case': 'a',
            'irrep': 'E15h'
        },
        {
            'N': 'double/2D11h#/clebsch_gordan/products/214/couplings/0',
            'case': 'a',
            'irrep': 'E17h'
        },
        {
            'N': 'double/2D11h#/clebsch_gordan/products/217/couplings/0',
            'case': 'a',
            'irrep': 'E19h'
        },
        {
            'N': 'double/2D11h#/clebsch_gordan/products/219/couplings/0',
            'case': 'a',
            'irrep': 'E21h'
        }
    ],
    'fusion': {
        'corepresentations': [
            'A1p',
            'A2p',
            'E1p',
            'E2p',
            'E3p',
            'E4p',
            'E5p',
            'A1pp',
            'A2pp',
            'E1pp',
            'E2pp',
            'E3pp',
            'E4pp',
            'E5pp',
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
            'E21h'
        ],
        'products': [
            {'a': 'A1p', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E7h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E9h', 'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]},
            {
                'a': 'A1p',
                'b': 'E11h',
                'terms': [{'corepresentation': 'E11h', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E13h',
                'terms': [{'corepresentation': 'E13h', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E15h',
                'terms': [{'corepresentation': 'E15h', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E17h',
                'terms': [{'corepresentation': 'E17h', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E19h',
                'terms': [{'corepresentation': 'E19h', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E21h',
                'terms': [{'corepresentation': 'E21h', 'multiplicity': 1}]
            },
            {'a': 'A2p', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E7h', 'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E9h', 'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]},
            {
                'a': 'A2p',
                'b': 'E11h',
                'terms': [{'corepresentation': 'E11h', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E13h',
                'terms': [{'corepresentation': 'E13h', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E15h',
                'terms': [{'corepresentation': 'E15h', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E17h',
                'terms': [{'corepresentation': 'E17h', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E19h',
                'terms': [{'corepresentation': 'E19h', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E21h',
                'terms': [{'corepresentation': 'E21h', 'multiplicity': 1}]
            },
            {
                'a': 'E1p',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E19h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E17h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E17h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E1h',
                'terms': [{'corepresentation': 'E21h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E3h',
                'terms': [{'corepresentation': 'E19h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E5h',
                'terms': [{'corepresentation': 'E17h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E7h',
                'terms': [{'corepresentation': 'E15h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E9h',
                'terms': [{'corepresentation': 'E13h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E11h',
                'terms': [{'corepresentation': 'E11h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E13h',
                'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E15h',
                'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E17h',
                'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E19h',
                'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E21h',
                'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E1h',
                'terms': [{'corepresentation': 'E21h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E3h',
                'terms': [{'corepresentation': 'E19h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E5h',
                'terms': [{'corepresentation': 'E17h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E7h',
                'terms': [{'corepresentation': 'E15h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E9h',
                'terms': [{'corepresentation': 'E13h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E11h',
                'terms': [{'corepresentation': 'E11h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E13h',
                'terms': [{'corepresentation': 'E9h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E15h',
                'terms': [{'corepresentation': 'E7h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E17h',
                'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E19h',
                'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E21h',
                'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E17h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E19h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E17h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E7h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E15h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E13h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E9h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E11h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E21h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'E19h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E7h', 'multiplicity': 1},
                    {'corepresentation': 'E17h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E9h', 'multiplicity': 1},
                    {'corepresentation': 'E15h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E11h', 'multiplicity': 1},
                    {'corepresentation': 'E13h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E7h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E7h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E9h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E9h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E11h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E11h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E13h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E13h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15h',
                'b': 'E15h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'E5p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E15h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E17h',
                'b': 'E17h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E17h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E17h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E19h',
                'b': 'E19h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E19h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E21h',
                'b': 'E21h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D11h#',
        'abstract_type': 'Z_11 : ((Z_4 x Z_2) : Z_2)',
        'centralizer': {'normalizer_index': 44, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D11h-1p#',
        'gap_smallgroup_id': [176, 30],
        'hermann_mauguin': "^d-22m21'",
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "2D_22h1'"},
        'symbol': "2D_11h1'",
        'symmetry_number': 'rotation/D11h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 44},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 46}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 92,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [23, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2D11h#/invariants/binary',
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
                            'degree': 44
                        }
                    ],
                    'irrep': 'A2p',
                    'module': 'double/2D11h#/invariants/binary/semi_invariants/0'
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
                            'degree': 24
                        }
                    ],
                    'irrep': 'A1pp',
                    'module': 'double/2D11h#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 22},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 24}
                    ],
                    'irrep': 'A2pp',
                    'module': 'double/2D11h#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': 'double/2D11h#/invariants/molien',
        'two_vectors': 'magnetic/D11h-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D11h-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D11h-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E3h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E3pp', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E5pp', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 1, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E7h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E4pp', 'multiplicity': 1}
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
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 1, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E9h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E11h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'A1pp', 'multiplicity': 1},
                        {'corepresentation': 'A2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E13h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E15h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E4pp', 'multiplicity': 1}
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
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 1, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E17h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E5pp', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 0, 0, 1, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E19h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E3pp', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E21h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 2},
                        {'corepresentation': 'E2p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 2},
                        {'corepresentation': 'E2p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 2},
                        {'corepresentation': 'E3pp', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 11], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 4, 0, 2, 0, 0, 0, 0, 1, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 3, 0, 1, 0, 0, 0, 0, 2, 0, 4]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2D11h#/spin_orbitals',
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
                'E21h': 1,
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
                'E3h': 0,
                'E5h': 0,
                'E7h': 0,
                'E9h': 1
            }
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D11h-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n39',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n39',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n39',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n39',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n13',
                'class_size': 22,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n13',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n34',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n03',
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
                'centralizer': 'n15',
                'class_size': 22,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n13',
                'class_size': 11,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n20',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n39',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n01'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n20',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n39',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n39',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n13',
                'class_size': 11,
                'covers': ['n01', 'n02'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n20',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n01', 'n03'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n39',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n01', 'n04'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n20',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n08',
                'class_size': 11,
                'covers': ['n05', 'n06', 'n07'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n20',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n13',
                'class_size': 11,
                'covers': ['n05', 'n08', 'n09'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n20',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n06', 'n08', 'n10'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n39',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n07', 'n08', 'n11'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n20',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n08',
                'class_size': 11,
                'covers': ['n05', 'n10', 'n11'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n20',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n08',
                'class_size': 11,
                'covers': ['n06', 'n09', 'n11'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n20',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 11,
                'covers': ['n07', 'n09', 'n10'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n20',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n19',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': True,
                'normalizer': 'n39',
                'order': 11,
                'record': 'double/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'n08',
                'class_size': 11,
                'covers': ['n12', 'n13', 'n14', 'n15', 'n16', 'n17', 'n18'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n20',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n01', 'n19'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': True,
                'normalizer': 'n39',
                'order': 22,
                'record': 'double/2C11#',
                'symbol': '2C_11'
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n02', 'n19'],
                'id': 'n22',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n33',
                'order': 22,
                'record': 'magnetic-double/D11-C11#',
                'symbol': 'D_11(C_11)'
            },
            {
                'centralizer': 'n34',
                'class_size': 2,
                'covers': ['n03', 'n19'],
                'id': 'n23',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n34',
                'order': 22,
                'record': 'magnetic-double/C11h-C11#',
                'symbol': 'C_11h(C_11)'
            },
            {
                'centralizer': 'n08',
                'class_size': 2,
                'covers': ['n04', 'n19'],
                'id': 'n24',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n35',
                'order': 22,
                'record': 'magnetic-double/C11v-C11#',
                'symbol': 'C_11v(C_11)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n05', 'n21'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': True,
                'normalizer': 'n39',
                'order': 44,
                'record': 'double/2D11#',
                'symbol': '2D_11'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n06', 'n21'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n18',
                'normal': True,
                'normalizer': 'n39',
                'order': 44,
                'record': 'double/2C11h#',
                'symbol': '2C_11h'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n07', 'n21'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n39',
                'order': 44,
                'record': 'double/2C11v#',
                'symbol': '2C_11v'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n08', 'n21'],
                'id': 'n28',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n39',
                'order': 44,
                'record': 'magnetic-double/2C11-1p#',
                'symbol': "2C_111'"
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n09', 'n21', 'n22'],
                'id': 'n29',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n39',
                'order': 44,
                'record': 'magnetic-double/2D11-C11#',
                'symbol': '2D_11(C_11)'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n10', 'n21', 'n23'],
                'id': 'n30',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n39',
                'order': 44,
                'record': 'magnetic-double/2C11h-C11#',
                'symbol': '2C_11h(C_11)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n11', 'n21', 'n24'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n39',
                'order': 44,
                'record': 'magnetic-double/2C11v-C11#',
                'symbol': '2C_11v(C_11)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n12', 'n25', 'n26', 'n27'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n39',
                'order': 88,
                'record': 'double/2D11h#',
                'symbol': '2D_11h'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n13', 'n25', 'n28', 'n29'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n39',
                'order': 88,
                'record': 'magnetic-double/2D11-1p#',
                'symbol': "2D_111'"
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n14', 'n26', 'n28', 'n30'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n39',
                'order': 88,
                'record': 'magnetic-double/2C11h-1p#',
                'symbol': "2C_11h1'"
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n15', 'n27', 'n28', 'n31'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n27',
                'normal': True,
                'normalizer': 'n39',
                'order': 88,
                'record': 'magnetic-double/2C11v-1p#',
                'symbol': "2C_11v1'"
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n16', 'n25', 'n30', 'n31'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n39',
                'order': 88,
                'record': 'magnetic-double/2D11h-D11#',
                'symbol': '2D_11h(D_11)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n17', 'n26', 'n29', 'n31'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n39',
                'order': 88,
                'record': 'magnetic-double/2D11h-C11h#',
                'symbol': '2D_11h(C_11h)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n18', 'n27', 'n29', 'n30'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n39',
                'order': 88,
                'record': 'magnetic-double/2D11h-C11v#',
                'symbol': '2D_11h(C_11v)'
            },
            {
                'centralizer': 'n08',
                'class_size': 1,
                'covers': ['n20', 'n32', 'n33', 'n34', 'n35', 'n36', 'n37', 'n38'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n39',
                'order': 176,
                'record': 'magnetic-double/2D11h-1p#',
                'symbol': "2D_11h1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E1pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E3h',
            'symmetrized_cube': [
                {'corepresentation': 'E3h', 'multiplicity': 1},
                {'corepresentation': 'E9h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E3pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E5h',
            'symmetrized_cube': [
                {'corepresentation': 'E5h', 'multiplicity': 1},
                {'corepresentation': 'E15h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E5pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E7h',
            'symmetrized_cube': [
                {'corepresentation': 'E7h', 'multiplicity': 1},
                {'corepresentation': 'E21h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E4pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E9h',
            'symmetrized_cube': [
                {'corepresentation': 'E9h', 'multiplicity': 1},
                {'corepresentation': 'E17h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E2pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E11h',
            'symmetrized_cube': [{'corepresentation': 'E11h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'A1pp', 'multiplicity': 1},
                {'corepresentation': 'A2pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E13h',
            'symmetrized_cube': [
                {'corepresentation': 'E5h', 'multiplicity': 1},
                {'corepresentation': 'E13h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E2pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E15h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E15h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E4pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E17h',
            'symmetrized_cube': [
                {'corepresentation': 'E7h', 'multiplicity': 1},
                {'corepresentation': 'E17h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E5pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E19h',
            'symmetrized_cube': [
                {'corepresentation': 'E13h', 'multiplicity': 1},
                {'corepresentation': 'E19h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E3pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E21h',
            'symmetrized_cube': [
                {'corepresentation': 'E19h', 'multiplicity': 1},
                {'corepresentation': 'E21h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E1pp', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2D11h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D11h-1p#/corepresentations',
    'vector_products': 'magnetic/D11h-1p#/fusion',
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1]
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 1, '2,1': 0, '2,2': 6, '3,1': 1},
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 2, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 2, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E9h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 6, '2,1': 0, '2,2': 6, '3,1': 6},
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 22], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 2, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 2, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E13h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 1, '2,1': 0, '2,2': 6, '3,1': 1},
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
            'level': 'E15h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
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
            'level': 'E19h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]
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
            'level': 'E21h',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1]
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
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1]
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
                    'denominator': [2, 2, 22],
                    'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [2, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 4, 0, 3, 0, 1, 0, 0, 0, 0, 1, 0, 1]
                }
            }
        }
    ]
}
