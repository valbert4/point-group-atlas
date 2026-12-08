# 2Oh-1p (2O_h1'): data/json/2Oh-1p.json as a Python dict of SymPy values.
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
            'class': 'C4',
            'element_order': 8,
            'inverse_class': 'bC4',
            'power_map': 'C23'
        },
        {
            'ambivalent': False,
            'class': 'bC4',
            'element_order': 8,
            'inverse_class': 'C4',
            'power_map': 'C23'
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
            'ambivalent': True,
            'class': 'C23',
            'element_order': 2,
            'inverse_class': 'C23',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'C26',
            'element_order': 2,
            'inverse_class': 'C26',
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
            'ambivalent': False,
            'class': 'S4',
            'element_order': 8,
            'inverse_class': 'bS4',
            'power_map': 'C23'
        },
        {
            'ambivalent': False,
            'class': 'bS4',
            'element_order': 8,
            'inverse_class': 'S4',
            'power_map': 'C23'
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
            'ambivalent': True,
            'class': 'sh',
            'element_order': 2,
            'inverse_class': 'sh',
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
            'Eg',
            'T1g',
            'T2g',
            'A1u',
            'A2u',
            'Eu',
            'T1u',
            'T2u',
            'E1hg',
            'E5hg',
            'G3hg',
            'E1hu',
            'E5hu',
            'G3hu'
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/14/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/14/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eg',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/17/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/17/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/18/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/19/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/20/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'parent_twoJ': 3,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/20/couplings/2',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 2,
                        'parent_twoJ': 5,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/20/couplings/3',
                        'separation': 'su2-parent'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/21/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/22/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1g',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/23/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'parent_twoJ': 3,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/23/couplings/2',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 2,
                        'parent_twoJ': 5,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/23/couplings/3',
                        'separation': 'su2-parent'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/24/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/25/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/26/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/26/couplings/2',
                        'separation': 'crossing-symmetric'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 2,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/26/couplings/3',
                        'separation': 'crossing-antisymmetric'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/27/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/28/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2g',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/29/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/29/couplings/2',
                        'separation': 'crossing-symmetric'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 2,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/29/couplings/3',
                        'separation': 'crossing-antisymmetric'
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/30/couplings/0',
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/32/couplings/0',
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/33/couplings/0',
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eu',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eu',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eu',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/44/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/44/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eu',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eu',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Eu',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/47/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/47/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/48/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/49/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1u',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/50/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'parent_twoJ': 3,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/50/couplings/2',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 2,
                        'parent_twoJ': 5,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/50/couplings/3',
                        'separation': 'su2-parent'
                    }
                ]
            },
            {
                'a': 'T1u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/52/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1u',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/53/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'parent_twoJ': 3,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/53/couplings/2',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 2,
                        'parent_twoJ': 5,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/53/couplings/3',
                        'separation': 'su2-parent'
                    }
                ]
            },
            {
                'a': 'T2u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/54/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2u',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/55/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2u',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/56/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/56/couplings/2',
                        'separation': 'crossing-symmetric'
                    },
                    {
                        'c': 'G3hu',
                        'kappa': 2,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/56/couplings/3',
                        'separation': 'crossing-antisymmetric'
                    }
                ]
            },
            {
                'a': 'T2u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/57/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2u',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2u',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/59/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/59/couplings/2',
                        'separation': 'crossing-symmetric'
                    },
                    {
                        'c': 'G3hg',
                        'kappa': 2,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/59/couplings/3',
                        'separation': 'crossing-antisymmetric'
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/60/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E5hg',
                'couplings': [
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/61/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/62/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/62/couplings/2',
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/63/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/64/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'Eu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/65/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/65/couplings/2',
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/66/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/67/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/67/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/68/couplings/1',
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/69/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hg',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'Eu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/70/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/70/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'G3hg',
                'b': 'G3hg',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/71/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/71/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'parent_twoJ': 2,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/71/couplings/3',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 2,
                        'parent_twoJ': 6,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/71/couplings/4',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/71/couplings/5',
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 2,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/71/couplings/6',
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            },
            {
                'a': 'G3hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'Eu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/72/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/72/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'G3hg',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'Eu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/73/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/73/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'G3hg',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/74/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Eu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/74/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 1,
                        'parent_twoJ': 2,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/74/couplings/3',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'T1u',
                        'kappa': 2,
                        'parent_twoJ': 6,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/74/couplings/4',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/74/couplings/5',
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'c': 'T2u',
                        'kappa': 2,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/74/couplings/6',
                        'separation': 'exchange-antisymmetric'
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/75/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E5hu',
                'couplings': [
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/76/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/77/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/77/couplings/2',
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
                        'pointer': 'double/2Oh#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/78/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5hu',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/79/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/79/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'G3hu',
                'b': 'G3hu',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/80/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'Eg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/80/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 1,
                        'parent_twoJ': 2,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/80/couplings/3',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'T1g',
                        'kappa': 2,
                        'parent_twoJ': 6,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/80/couplings/4',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/80/couplings/5',
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'c': 'T2g',
                        'kappa': 2,
                        'phase': 'i',
                        'pointer': 'double/2Oh#/clebsch_gordan/products/80/couplings/6',
                        'separation': 'exchange-antisymmetric'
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(4,1),
                Rational(-4,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(0,1),
                Rational(0,1),
                Rational(4,1),
                Rational(-4,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-1,1),
                Rational(1,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(4,1),
                Rational(-4,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-4,1),
                Rational(4,1),
                Rational(0,1),
                Rational(0,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1)
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C4'],
            ['bC4'],
            ['C3'],
            ['bC3'],
            ['C23'],
            ['C26'],
            ['i'],
            ['bi'],
            ['S4'],
            ['bS4'],
            ['S6'],
            ['bS6'],
            ['sh'],
            ['sd']
        ],
        'rows': [['E1hg'], ['E5hg'], ['G3hg'], ['E1hu'], ['E5hu'], ['G3hu']]
    },
    'corepresentations': [
        {
            'N': 'double/2Oh#/clebsch_gordan/products/60/couplings/0',
            'case': 'a',
            'irrep': 'E1hg'
        },
        {
            'N': 'double/2Oh#/clebsch_gordan/products/66/couplings/0',
            'case': 'a',
            'irrep': 'E5hg'
        },
        {
            'N': 'double/2Oh#/clebsch_gordan/products/71/couplings/0',
            'case': 'a',
            'irrep': 'G3hg'
        },
        {
            'N': 'double/2Oh#/clebsch_gordan/products/75/couplings/0',
            'case': 'a',
            'irrep': 'E1hu'
        },
        {
            'N': 'double/2Oh#/clebsch_gordan/products/78/couplings/0',
            'case': 'a',
            'irrep': 'E5hu'
        },
        {
            'N': 'double/2Oh#/clebsch_gordan/products/80/couplings/0',
            'case': 'a',
            'irrep': 'G3hu'
        }
    ],
    'fusion': {
        'corepresentations': [
            'A1g',
            'A2g',
            'Eg',
            'T1g',
            'T2g',
            'A1u',
            'A2u',
            'Eu',
            'T1u',
            'T2u',
            'E1hg',
            'E5hg',
            'G3hg',
            'E1hu',
            'E5hu',
            'G3hu'
        ],
        'products': [
            {
                'a': 'A1g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'G3hg',
                'terms': [{'corepresentation': 'G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1g',
                'b': 'G3hu',
                'terms': [{'corepresentation': 'G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'G3hg',
                'terms': [{'corepresentation': 'G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2g',
                'b': 'G3hu',
                'terms': [{'corepresentation': 'G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Eg',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Eg',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Eg',
                'b': 'G3hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Eg',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Eg',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Eg',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1g',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1g',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1g',
                'b': 'G3hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 2}
                ]
            },
            {
                'a': 'T1g',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1g',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1g',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 2}
                ]
            },
            {
                'a': 'T2g',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2g',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2g',
                'b': 'G3hg',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 2}
                ]
            },
            {
                'a': 'T2g',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2g',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2g',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 2}
                ]
            },
            {
                'a': 'A1u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'G3hg',
                'terms': [{'corepresentation': 'G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'A1u',
                'b': 'G3hu',
                'terms': [{'corepresentation': 'G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E5hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'G3hg',
                'terms': [{'corepresentation': 'G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E5hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'A2u',
                'b': 'G3hu',
                'terms': [{'corepresentation': 'G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Eu',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Eu',
                'b': 'E5hg',
                'terms': [{'corepresentation': 'G3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Eu',
                'b': 'G3hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Eu',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Eu',
                'b': 'E5hu',
                'terms': [{'corepresentation': 'G3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Eu',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1u',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1u',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1u',
                'b': 'G3hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 2}
                ]
            },
            {
                'a': 'T1u',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1u',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1u',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 2}
                ]
            },
            {
                'a': 'T2u',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2u',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2u',
                'b': 'G3hg',
                'terms': [
                    {'corepresentation': 'E1hu', 'multiplicity': 1},
                    {'corepresentation': 'E5hu', 'multiplicity': 1},
                    {'corepresentation': 'G3hu', 'multiplicity': 2}
                ]
            },
            {
                'a': 'T2u',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2u',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2u',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'E1hg', 'multiplicity': 1},
                    {'corepresentation': 'E5hg', 'multiplicity': 1},
                    {'corepresentation': 'G3hg', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'G3hg',
                'terms': [
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'Eu', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E5hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'G3hg',
                'terms': [
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hg',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'Eu', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'G3hg',
                'b': 'G3hg',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 2},
                    {'corepresentation': 'T2g', 'multiplicity': 2}
                ]
            },
            {
                'a': 'G3hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'Eu', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'G3hg',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'Eu', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 1},
                    {'corepresentation': 'T2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'G3hg',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'Eu', 'multiplicity': 1},
                    {'corepresentation': 'T1u', 'multiplicity': 2},
                    {'corepresentation': 'T2u', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hu',
                'b': 'E5hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5hu',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 1},
                    {'corepresentation': 'T2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'G3hu',
                'b': 'G3hu',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'Eg', 'multiplicity': 1},
                    {'corepresentation': 'T1g', 'multiplicity': 2},
                    {'corepresentation': 'T2g', 'multiplicity': 2}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2Oh#',
        'abstract_type': 'Z_2 x (((Z_4 x Z_2) : Z_2) : S_3)',
        'centralizer': {'normalizer_index': 24, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/Oh-1p#',
        'gap_smallgroup_id': [192, 1480],
        'hermann_mauguin': "^dm-3m1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 1, 'symbol': "2O_h1'"},
        'symbol': "2O_h1'",
        'symmetry_number': 'rotation/Oh#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 8},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 12},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 18}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 36,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [0, 3, 0], 'value': Rational(-108,1)},
                    {'exponents': [3, 1, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2Oh#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 6},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 12}
                    ],
                    'irrep': 'A2g',
                    'module': 'double/2Oh#/invariants/binary/semi_invariants/0'
                }
            ]
        },
        'higher': [
            {
                'case': 'a',
                'corepresentation': 'G3hg',
                'dim': 4,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 4}], 'degree': 6},
                    {'components': [{'e': Rational(1,1), 'generator': 5}], 'degree': 6},
                    {'components': [{'e': Rational(1,1), 'generator': 6}], 'degree': 6},
                    {'components': [{'e': Rational(1,1), 'generator': 7}], 'degree': 8},
                    {'components': [{'e': Rational(1,1), 'generator': 8}], 'degree': 8},
                    {'components': [{'e': Rational(1,1), 'generator': 9}], 'degree': 8},
                    {'components': [{'e': Rational(1,1), 'generator': 10}], 'degree': 8},
                    {'components': [{'e': Rational(1,1), 'generator': 11}], 'degree': 10},
                    {'components': [{'e': Rational(1,1), 'generator': 12}], 'degree': 10}
                ],
                'ring': 'double/2O#/invariants/higher/0'
            },
            {
                'case': 'a',
                'corepresentation': 'G3hu',
                'dim': 4,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 4},
                    {'components': [{'e': Rational(1,1), 'generator': 4}], 'degree': 6},
                    {'components': [{'e': Rational(1,1), 'generator': 5}], 'degree': 6},
                    {'components': [{'e': Rational(1,1), 'generator': 6}], 'degree': 6},
                    {'components': [{'e': Rational(1,1), 'generator': 7}], 'degree': 8},
                    {'components': [{'e': Rational(1,1), 'generator': 8}], 'degree': 8},
                    {'components': [{'e': Rational(1,1), 'generator': 9}], 'degree': 8},
                    {'components': [{'e': Rational(1,1), 'generator': 10}], 'degree': 8},
                    {'components': [{'e': Rational(1,1), 'generator': 11}], 'degree': 10},
                    {'components': [{'e': Rational(1,1), 'generator': 12}], 'degree': 10}
                ],
                'ring': 'double/2O#/invariants/higher/0'
            }
        ],
        'molien': 'double/2Oh#/invariants/molien',
        'two_vectors': 'magnetic/Oh-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/Oh-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2Oh-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1hg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'T1g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5hg',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'T1g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 4,
                'kramers': True,
                'level': 'G3hg',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'multiplicity': 1},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'T1g', 'multiplicity': 2},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 2, 0, 4, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 1, 0, 2, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1hu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'T1g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5hu',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'T1g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 4,
                'kramers': True,
                'level': 'G3hu',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'multiplicity': 1},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'T1g', 'multiplicity': 2},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 2, 0, 4, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 1, 0, 2, 0, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A1g', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'T1g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'Eg', 'multiplicity': 1},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'T1g', 'multiplicity': 2},
                        {'corepresentation': 'T2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 2, 0, 4, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 1, 0, 2, 0, 2]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2Oh#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {'E1hg': 1, 'E1hu': 0, 'E5hg': 0, 'E5hu': 0, 'G3hg': 0, 'G3hu': 0},
            {'E1hg': 0, 'E1hu': 0, 'E5hg': 0, 'E5hu': 0, 'G3hg': 1, 'G3hu': 0},
            {'E1hg': 0, 'E1hu': 0, 'E5hg': 1, 'E5hu': 0, 'G3hg': 1, 'G3hu': 0},
            {'E1hg': 1, 'E1hu': 0, 'E5hg': 1, 'E5hu': 0, 'G3hg': 1, 'G3hu': 0},
            {'E1hg': 1, 'E1hu': 0, 'E5hg': 0, 'E5hu': 0, 'G3hg': 2, 'G3hu': 0},
            {'E1hg': 1, 'E1hu': 0, 'E5hg': 1, 'E5hu': 0, 'G3hg': 2, 'G3hu': 0},
            {'E1hg': 1, 'E1hu': 0, 'E5hg': 2, 'E5hu': 0, 'G3hg': 2, 'G3hu': 0}
        ],
        'twoJ_max': 13,
        'u': [
            {'E1hg': 0, 'E1hu': 1, 'E5hg': 0, 'E5hu': 0, 'G3hg': 0, 'G3hu': 0},
            {'E1hg': 0, 'E1hu': 0, 'E5hg': 0, 'E5hu': 0, 'G3hg': 0, 'G3hu': 1},
            {'E1hg': 0, 'E1hu': 0, 'E5hg': 0, 'E5hu': 1, 'G3hg': 0, 'G3hu': 1},
            {'E1hg': 0, 'E1hu': 1, 'E5hg': 0, 'E5hu': 1, 'G3hg': 0, 'G3hu': 1},
            {'E1hg': 0, 'E1hu': 1, 'E5hg': 0, 'E5hu': 0, 'G3hg': 0, 'G3hu': 2},
            {'E1hg': 0, 'E1hu': 1, 'E5hg': 0, 'E5hu': 1, 'G3hg': 0, 'G3hu': 2},
            {'E1hg': 0, 'E1hu': 1, 'E5hg': 0, 'E5hu': 2, 'G3hg': 0, 'G3hu': 2}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/Oh-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n152',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n152',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n152',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n152',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n152',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n152',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n152',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n152',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n123',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n123',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n88',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n88',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n123',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n123',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n88',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n88',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n116',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n140',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n144',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n01'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n127',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n152',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n152',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n144',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n01'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n127',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n152',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n152',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n01', 'n04'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n144',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n01', 'n05'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n127',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n152',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n152',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n01', 'n06'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n144',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n01', 'n07'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n127',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n123',
                'class_size': 6,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n20',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n123',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n123',
                'class_size': 6,
                'covers': ['n03', 'n04', 'n06'],
                'id': 'n21',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n123',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n88',
                'class_size': 12,
                'covers': ['n02', 'n05', 'n07'],
                'id': 'n22',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n88',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n88',
                'class_size': 12,
                'covers': ['n03', 'n05', 'n07'],
                'id': 'n23',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n88',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n116',
                'class_size': 4,
                'covers': ['n01', 'n08'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n140',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n116',
                'class_size': 4,
                'covers': ['n02', 'n08'],
                'id': 'n25',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n46',
                'normal': False,
                'normalizer': 'n140',
                'order': 6,
                'record': 'double/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': 'n116',
                'class_size': 4,
                'covers': ['n03', 'n08'],
                'id': 'n26',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n46',
                'normal': False,
                'normalizer': 'n140',
                'order': 6,
                'record': 'double/S6b#',
                'symbol': 'S_6b'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n05', 'n08'],
                'id': 'n27',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': False,
                'normalizer': 'n140',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n05', 'n08'],
                'id': 'n28',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': False,
                'normalizer': 'n140',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n07', 'n08'],
                'id': 'n29',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n51',
                'normal': False,
                'normalizer': 'n140',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n07', 'n08'],
                'id': 'n30',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n51',
                'normal': False,
                'normalizer': 'n140',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n09'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n09'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n152',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n09', 'n10'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n09', 'n11', 'n12'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n09'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'double/2S4#',
                'symbol': '2S_4'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n09', 'n12'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n09', 'n13'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n10', 'n11', 'n13'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n42',
                'class_size': 6,
                'covers': ['n10', 'n12', 'n13'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n09', 'n14', 'n15'],
                'id': 'n40',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n10', 'n14', 'n16'],
                'id': 'n41',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n152',
                'class_size': 1,
                'covers': ['n11', 'n14', 'n17'],
                'id': 'n42',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n152',
                'order': 8,
                'record': 'magnetic-double/2S2-1p#',
                'symbol': "2S_21'"
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n12', 'n14', 'n18'],
                'id': 'n43',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n13', 'n14', 'n19'],
                'id': 'n44',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n09'],
                'id': 'n45',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2C4-C2#',
                'symbol': '2C_4(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n09', 'n15'],
                'id': 'n46',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n09', 'n16'],
                'id': 'n47',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 6,
                'covers': ['n10', 'n15', 'n16'],
                'id': 'n48',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n09', 'n17', 'n18'],
                'id': 'n49',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n11', 'n15', 'n18', 'n20', 'n21'],
                'id': 'n50',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n12', 'n15', 'n17'],
                'id': 'n51',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n09'],
                'id': 'n52',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2S4-C2#',
                'symbol': '2S_4(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n09', 'n18'],
                'id': 'n53',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 6,
                'covers': ['n12', 'n15', 'n18'],
                'id': 'n54',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': False,
                'normalizer': 'n125',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n09', 'n19'],
                'id': 'n55',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': False,
                'normalizer': 'n144',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 6,
                'covers': ['n13', 'n15', 'n19'],
                'id': 'n56',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n38',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n10', 'n17', 'n19'],
                'id': 'n57',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n39',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n11', 'n16', 'n19', 'n22', 'n23'],
                'id': 'n58',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n13', 'n16', 'n17'],
                'id': 'n59',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 6,
                'covers': ['n10', 'n18', 'n19'],
                'id': 'n60',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n42',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 6,
                'covers': ['n12', 'n16', 'n19'],
                'id': 'n61',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 6,
                'covers': ['n13', 'n16', 'n18'],
                'id': 'n62',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n44',
                'normal': False,
                'normalizer': 'n127',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n10', 'n24'],
                'id': 'n63',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'double/2D3#',
                'symbol': '2D_3'
            },
            {
                'centralizer': 'n116',
                'class_size': 4,
                'covers': ['n11', 'n24', 'n25', 'n26'],
                'id': 'n64',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n46',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'double/2S6#',
                'symbol': '2S_6'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n13', 'n24'],
                'id': 'n65',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n47',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'double/2C3v#',
                'symbol': '2C_3v'
            },
            {
                'centralizer': 'n116',
                'class_size': 4,
                'covers': ['n14', 'n24'],
                'id': 'n66',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n48',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'magnetic-double/2C3-1p#',
                'symbol': "2C_31'"
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n16', 'n24', 'n27', 'n28'],
                'id': 'n67',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n116',
                'class_size': 4,
                'covers': ['n17', 'n24'],
                'id': 'n68',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n50',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'magnetic-double/2S6-C3#',
                'symbol': '2S_6(C_3)'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n19', 'n24', 'n29', 'n30'],
                'id': 'n69',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n51',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n22', 'n25', 'n27', 'n29'],
                'id': 'n70',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n97',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'magnetic-double/D3d-S6#',
                'symbol': 'D_3d(S_6)'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n22', 'n25', 'n28', 'n30'],
                'id': 'n71',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n97',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'magnetic-double/D3d-S6#',
                'symbol': 'D_3d(S_6)'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n23', 'n26', 'n27', 'n30'],
                'id': 'n72',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n97',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'magnetic-double/D3d-S6b#',
                'symbol': 'D_3d(S_6)b'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n23', 'n26', 'n28', 'n29'],
                'id': 'n73',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n97',
                'normal': False,
                'normalizer': 'n140',
                'order': 12,
                'record': 'magnetic-double/D3d-S6b#',
                'symbol': 'D_3d(S_6)b'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n31', 'n32', 'n33'],
                'id': 'n74',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n52',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'double/2D4#',
                'symbol': '2D_4'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n31', 'n34', 'n35'],
                'id': 'n75',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n53',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'double/2C4h#',
                'symbol': '2C_4h'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n31', 'n36', 'n37'],
                'id': 'n76',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n54',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'double/2C4v#',
                'symbol': '2C_4v'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n32', 'n34', 'n36'],
                'id': 'n77',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n55',
                'normal': True,
                'normalizer': 'n152',
                'order': 16,
                'record': 'double/2D2h#',
                'symbol': '2D_2h'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n32', 'n35', 'n37'],
                'id': 'n78',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n56',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'double/2D2d#',
                'symbol': '2D_2d'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n33', 'n34', 'n37', 'n38', 'n39'],
                'id': 'n79',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n57',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'double/2D2h#',
                'symbol': '2D_2h'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n33', 'n35', 'n36'],
                'id': 'n80',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n58',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'double/2D2d#',
                'symbol': '2D_2d'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n31', 'n40', 'n45'],
                'id': 'n81',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n59',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2C4-1p#',
                'symbol': "2C_41'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n32', 'n40', 'n46'],
                'id': 'n82',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n60',
                'normal': True,
                'normalizer': 'n152',
                'order': 16,
                'record': 'magnetic-double/2D2-1p#',
                'symbol': "2D_21'"
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n33', 'n40', 'n41', 'n47', 'n48'],
                'id': 'n83',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n61',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2-1p#',
                'symbol': "2D_21'"
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n34', 'n40', 'n42', 'n43', 'n49', 'n50', 'n51'],
                'id': 'n84',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n62',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n35', 'n40', 'n52'],
                'id': 'n85',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n63',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2S4-1p#',
                'symbol': "2S_41'"
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n36', 'n40', 'n43', 'n53', 'n54'],
                'id': 'n86',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n64',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n37', 'n40', 'n44', 'n55', 'n56'],
                'id': 'n87',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n65',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n88',
                'class_size': 6,
                'covers': ['n38', 'n41', 'n42', 'n44', 'n57', 'n58', 'n59'],
                'id': 'n88',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n66',
                'normal': False,
                'normalizer': 'n127',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 6,
                'covers': ['n39', 'n41', 'n43', 'n44', 'n60', 'n61', 'n62'],
                'id': 'n89',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n67',
                'normal': False,
                'normalizer': 'n127',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n31', 'n46', 'n47'],
                'id': 'n90',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n68',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D4-C4#',
                'symbol': '2D_4(C_4)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n32', 'n45', 'n47'],
                'id': 'n91',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n69',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D4-D2#',
                'symbol': '2D_4(D_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n33', 'n45', 'n46'],
                'id': 'n92',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n70',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D4-D2#',
                'symbol': '2D_4(D_2)'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n31', 'n49', 'n52'],
                'id': 'n93',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n71',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2C4h-C4#',
                'symbol': '2C_4h(C_4)'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n34', 'n45', 'n52'],
                'id': 'n94',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n72',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2C4h-C2h#',
                'symbol': '2C_4h(C_2h)'
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n35', 'n45', 'n49'],
                'id': 'n95',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n73',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2C4h-S4#',
                'symbol': '2C_4h(S_4)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n31', 'n53', 'n55'],
                'id': 'n96',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n74',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2C4v-C4#',
                'symbol': '2C_4v(C_4)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n36', 'n45', 'n55'],
                'id': 'n97',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n75',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2C4v-C2v#',
                'symbol': '2C_4v(C_2v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n37', 'n45', 'n53'],
                'id': 'n98',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n76',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2C4v-C2v#',
                'symbol': '2C_4v(C_2v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n32', 'n49', 'n53'],
                'id': 'n99',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n77',
                'normal': True,
                'normalizer': 'n152',
                'order': 16,
                'record': 'magnetic-double/2D2h-D2#',
                'symbol': '2D_2h(D_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n34', 'n46', 'n50', 'n53', 'n54'],
                'id': 'n100',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n78',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n36', 'n46', 'n49', 'n51', 'n54'],
                'id': 'n101',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n79',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n32', 'n52', 'n55'],
                'id': 'n102',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n80',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2d-D2#',
                'symbol': '2D_2d(D_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n35', 'n46', 'n55'],
                'id': 'n103',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n81',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n37', 'n46', 'n52'],
                'id': 'n104',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n82',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2d-C2v#',
                'symbol': '2D_2d(C_2v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n33', 'n49', 'n55', 'n57', 'n60'],
                'id': 'n105',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n83',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2h-D2#',
                'symbol': '2D_2h(D_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n34', 'n47', 'n55', 'n58', 'n61'],
                'id': 'n106',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n84',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n37', 'n47', 'n49', 'n59', 'n62'],
                'id': 'n107',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n85',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 6,
                'covers': ['n38', 'n48', 'n50', 'n56', 'n58', 'n60', 'n62'],
                'id': 'n108',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n86',
                'normal': False,
                'normalizer': 'n127',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 6,
                'covers': ['n39', 'n48', 'n51', 'n56', 'n57', 'n59', 'n61'],
                'id': 'n109',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n87',
                'normal': False,
                'normalizer': 'n127',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n33', 'n52', 'n53'],
                'id': 'n110',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n88',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2d-D2#',
                'symbol': '2D_2d(D_2)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n35', 'n47', 'n53'],
                'id': 'n111',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n89',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2d-S4#',
                'symbol': '2D_2d(S_4)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n36', 'n47', 'n52'],
                'id': 'n112',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n90',
                'normal': False,
                'normalizer': 'n144',
                'order': 16,
                'record': 'magnetic-double/2D2d-C2v#',
                'symbol': '2D_2d(C_2v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n24', 'n32'],
                'id': 'n113',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n91',
                'normal': True,
                'normalizer': 'n152',
                'order': 24,
                'record': 'double/2T#',
                'symbol': '2T'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n38', 'n63', 'n64', 'n65'],
                'id': 'n114',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n92',
                'normal': False,
                'normalizer': 'n140',
                'order': 24,
                'record': 'double/2D3d#',
                'symbol': '2D_3d'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n41', 'n63', 'n66', 'n67'],
                'id': 'n115',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n93',
                'normal': False,
                'normalizer': 'n140',
                'order': 24,
                'record': 'magnetic-double/2D3-1p#',
                'symbol': "2D_31'"
            },
            {
                'centralizer': 'n116',
                'class_size': 4,
                'covers': ['n42', 'n64', 'n66', 'n68'],
                'id': 'n116',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n94',
                'normal': False,
                'normalizer': 'n140',
                'order': 24,
                'record': 'magnetic-double/2S6-1p#',
                'symbol': "2S_61'"
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n44', 'n65', 'n66', 'n69'],
                'id': 'n117',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n95',
                'normal': False,
                'normalizer': 'n140',
                'order': 24,
                'record': 'magnetic-double/2C3v-1p#',
                'symbol': "2C_3v1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n57', 'n63', 'n68', 'n69'],
                'id': 'n118',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n96',
                'normal': False,
                'normalizer': 'n140',
                'order': 24,
                'record': 'magnetic-double/2D3d-D3#',
                'symbol': '2D_3d(D_3)'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n58', 'n64', 'n67', 'n69', 'n70', 'n71', 'n72', 'n73'],
                'id': 'n119',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n97',
                'normal': False,
                'normalizer': 'n140',
                'order': 24,
                'record': 'magnetic-double/2D3d-S6#',
                'symbol': '2D_3d(S_6)'
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n59', 'n65', 'n67', 'n68'],
                'id': 'n120',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n98',
                'normal': False,
                'normalizer': 'n140',
                'order': 24,
                'record': 'magnetic-double/2D3d-C3v#',
                'symbol': '2D_3d(C_3v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n74', 'n75', 'n76', 'n77', 'n78', 'n79', 'n80'],
                'id': 'n121',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n99',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'double/2D4h#',
                'symbol': '2D_4h'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n74', 'n81', 'n82', 'n83', 'n90', 'n91', 'n92'],
                'id': 'n122',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n100',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D4-1p#',
                'symbol': "2D_41'"
            },
            {
                'centralizer': 'n123',
                'class_size': 3,
                'covers': ['n75', 'n81', 'n84', 'n85', 'n93', 'n94', 'n95'],
                'id': 'n123',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n101',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2C4h-1p#',
                'symbol': "2C_4h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n76', 'n81', 'n86', 'n87', 'n96', 'n97', 'n98'],
                'id': 'n124',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n102',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2C4v-1p#',
                'symbol': "2C_4v1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n77', 'n82', 'n84', 'n86', 'n99', 'n100', 'n101'],
                'id': 'n125',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n103',
                'normal': True,
                'normalizer': 'n152',
                'order': 32,
                'record': 'magnetic-double/2D2h-1p#',
                'symbol': "2D_2h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n78', 'n82', 'n85', 'n87', 'n102', 'n103', 'n104'],
                'id': 'n126',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n104',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D2d-1p#',
                'symbol': "2D_2d1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n79', 'n83', 'n84', 'n87', 'n88', 'n89', 'n105', 'n106', 'n107', 'n108', 'n109'],
                'id': 'n127',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n105',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D2h-1p#',
                'symbol': "2D_2h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n80', 'n83', 'n85', 'n86', 'n110', 'n111', 'n112'],
                'id': 'n128',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n106',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D2d-1p#',
                'symbol': "2D_2d1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n74', 'n93', 'n96', 'n99', 'n102', 'n105', 'n110'],
                'id': 'n129',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n107',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D4h-D4#',
                'symbol': '2D_4h(D_4)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n75', 'n90', 'n96', 'n100', 'n103', 'n106', 'n111'],
                'id': 'n130',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n108',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D4h-C4h#',
                'symbol': '2D_4h(C_4h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n76', 'n90', 'n93', 'n101', 'n104', 'n107', 'n112'],
                'id': 'n131',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n109',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D4h-C4v#',
                'symbol': '2D_4h(C_4v)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n77', 'n91', 'n94', 'n97', 'n102', 'n106', 'n112'],
                'id': 'n132',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n110',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D4h-D2h#',
                'symbol': '2D_4h(D_2h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n78', 'n91', 'n95', 'n98', 'n99', 'n107', 'n111'],
                'id': 'n133',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n111',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D4h-D2d#',
                'symbol': '2D_4h(D_2d)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n79', 'n92', 'n94', 'n98', 'n100', 'n104', 'n110'],
                'id': 'n134',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n112',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D4h-D2h#',
                'symbol': '2D_4h(D_2h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': ['n80', 'n92', 'n95', 'n97', 'n101', 'n103', 'n105'],
                'id': 'n135',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n113',
                'normal': False,
                'normalizer': 'n144',
                'order': 32,
                'record': 'magnetic-double/2D4h-D2d#',
                'symbol': '2D_4h(D_2d)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n63', 'n74', 'n113'],
                'id': 'n136',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n114',
                'normal': True,
                'normalizer': 'n152',
                'order': 48,
                'record': 'double/2O#',
                'symbol': '2O'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n64', 'n77', 'n113'],
                'id': 'n137',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n115',
                'normal': True,
                'normalizer': 'n152',
                'order': 48,
                'record': 'double/2Th#',
                'symbol': '2T_h'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n65', 'n78', 'n113'],
                'id': 'n138',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n116',
                'normal': True,
                'normalizer': 'n152',
                'order': 48,
                'record': 'double/2Td#',
                'symbol': '2T_d'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n66', 'n82', 'n113'],
                'id': 'n139',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n117',
                'normal': True,
                'normalizer': 'n152',
                'order': 48,
                'record': 'magnetic-double/2T-1p#',
                'symbol': "2T1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 4,
                'covers': ['n88', 'n114', 'n115', 'n116', 'n117', 'n118', 'n119', 'n120'],
                'id': 'n140',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n118',
                'normal': False,
                'normalizer': 'n140',
                'order': 48,
                'record': 'magnetic-double/2D3d-1p#',
                'symbol': "2D_3d1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n67', 'n91', 'n113'],
                'id': 'n141',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n119',
                'normal': True,
                'normalizer': 'n152',
                'order': 48,
                'record': 'magnetic-double/2O-T#',
                'symbol': '2O(T)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n68', 'n99', 'n113'],
                'id': 'n142',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n120',
                'normal': True,
                'normalizer': 'n152',
                'order': 48,
                'record': 'magnetic-double/2Th-T#',
                'symbol': '2T_h(T)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n69', 'n102', 'n113'],
                'id': 'n143',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n121',
                'normal': True,
                'normalizer': 'n152',
                'order': 48,
                'record': 'magnetic-double/2Td-T#',
                'symbol': '2T_d(T)'
            },
            {
                'centralizer': 'n42',
                'class_size': 3,
                'covers': [
                    'n121',
                    'n122',
                    'n123',
                    'n124',
                    'n125',
                    'n126',
                    'n127',
                    'n128',
                    'n129',
                    'n130',
                    'n131',
                    'n132',
                    'n133',
                    'n134',
                    'n135'
                ],
                'id': 'n144',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n122',
                'normal': False,
                'normalizer': 'n144',
                'order': 64,
                'record': 'magnetic-double/2D4h-1p#',
                'symbol': "2D_4h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n114', 'n121', 'n136', 'n137', 'n138'],
                'id': 'n145',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n123',
                'normal': True,
                'normalizer': 'n152',
                'order': 96,
                'record': 'double/2Oh#',
                'symbol': '2O_h'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n115', 'n122', 'n136', 'n139', 'n141'],
                'id': 'n146',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n124',
                'normal': True,
                'normalizer': 'n152',
                'order': 96,
                'record': 'magnetic-double/2O-1p#',
                'symbol': "2O1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n116', 'n125', 'n137', 'n139', 'n142'],
                'id': 'n147',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n125',
                'normal': True,
                'normalizer': 'n152',
                'order': 96,
                'record': 'magnetic-double/2Th-1p#',
                'symbol': "2T_h1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n117', 'n126', 'n138', 'n139', 'n143'],
                'id': 'n148',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n126',
                'normal': True,
                'normalizer': 'n152',
                'order': 96,
                'record': 'magnetic-double/2Td-1p#',
                'symbol': "2T_d1'"
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n118', 'n129', 'n136', 'n142', 'n143'],
                'id': 'n149',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n127',
                'normal': True,
                'normalizer': 'n152',
                'order': 96,
                'record': 'magnetic-double/2Oh-O#',
                'symbol': '2O_h(O)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n119', 'n132', 'n137', 'n141', 'n143'],
                'id': 'n150',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n128',
                'normal': True,
                'normalizer': 'n152',
                'order': 96,
                'record': 'magnetic-double/2Oh-Th#',
                'symbol': '2O_h(T_h)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n120', 'n133', 'n138', 'n141', 'n142'],
                'id': 'n151',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n129',
                'normal': True,
                'normalizer': 'n152',
                'order': 96,
                'record': 'magnetic-double/2Oh-Td#',
                'symbol': '2O_h(T_d)'
            },
            {
                'centralizer': 'n42',
                'class_size': 1,
                'covers': ['n140', 'n144', 'n145', 'n146', 'n147', 'n148', 'n149', 'n150', 'n151'],
                'id': 'n152',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n130',
                'normal': True,
                'normalizer': 'n152',
                'order': 192,
                'record': 'magnetic-double/2Oh-1p#',
                'symbol': "2O_h1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E1hg',
            'symmetrized_cube': [{'corepresentation': 'G3hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'T1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E5hg',
            'symmetrized_cube': [{'corepresentation': 'G3hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'T1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'multiplicity': 1},
                {'corepresentation': 'T2g', 'multiplicity': 1}
            ],
            'corepresentation': 'G3hg',
            'symmetrized_cube': [
                {'corepresentation': 'E1hg', 'multiplicity': 1},
                {'corepresentation': 'E5hg', 'multiplicity': 1},
                {'corepresentation': 'G3hg', 'multiplicity': 4}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'T1g', 'multiplicity': 2},
                {'corepresentation': 'T2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E1hu',
            'symmetrized_cube': [{'corepresentation': 'G3hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'T1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'corepresentation': 'E5hu',
            'symmetrized_cube': [{'corepresentation': 'G3hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'T1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'Eg', 'multiplicity': 1},
                {'corepresentation': 'T2g', 'multiplicity': 1}
            ],
            'corepresentation': 'G3hu',
            'symmetrized_cube': [
                {'corepresentation': 'E1hu', 'multiplicity': 1},
                {'corepresentation': 'E5hu', 'multiplicity': 1},
                {'corepresentation': 'G3hu', 'multiplicity': 4}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'T1g', 'multiplicity': 2},
                {'corepresentation': 'T2g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2Oh#/character_table/irreps',
    'vector_corepresentations': 'magnetic/Oh-1p#/corepresentations',
    'vector_products': 'magnetic/Oh-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 3, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 3, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1hg',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 3, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 3, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5hg',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 9, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 9, '1,3': 9, '2,1': 9, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 9, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 11, '2,1': 0, '2,2': 12, '3,1': 11},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'G3hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 2, 1, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 3, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 3, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1hu',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 3, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 3, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5hu',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 9, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 9, '1,3': 9, '2,1': 9, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 9, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 11, '2,1': 0, '2,2': 12, '3,1': 11},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'G3hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 2, 1, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 3, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 3, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 3, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 3, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 4, 6], 'numerator': [1, 1, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 4, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 9, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 9, '1,3': 9, '2,1': 9, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 9, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 11, '2,1': 0, '2,2': 12, '3,1': 11},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 2, 1, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        }
    ]
}
