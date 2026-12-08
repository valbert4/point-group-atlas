# O3-1p (O(3)1'): data/json/O3-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'class_space': 'rotation/O3#/character_functions/class_space',
    'clebsch_gordan': {
        'J_max_tabulated': 10,
        'corepresentations': [
            'D^(0,+)',
            'D^(1,+)',
            'D^(2,+)',
            'D^(3,+)',
            'D^(4,+)',
            'D^(5,+)',
            'D^(6,+)',
            'D^(7,+)',
            'D^(8,+)',
            'D^(9,+)',
            'D^(10,+)'
        ],
        'group': "O(3)1'",
        'kind': 'table',
        'products': [
            {
                'a': 'D^(0,+)',
                'b': 'D^(0,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0,+)',
                'b': 'D^(1,+)',
                'couplings': [
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0,+)',
                'b': 'D^(2,+)',
                'couplings': [
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0,+)',
                'b': 'D^(3,+)',
                'couplings': [
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0,+)',
                'b': 'D^(4,+)',
                'couplings': [
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0,+)',
                'b': 'D^(5,+)',
                'couplings': [
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0,+)',
                'b': 'D^(6,+)',
                'couplings': [
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0,+)',
                'b': 'D^(7,+)',
                'couplings': [
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0,+)',
                'b': 'D^(8,+)',
                'couplings': [
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0,+)',
                'b': 'D^(9,+)',
                'couplings': [
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1,+)',
                'b': 'D^(1,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/11/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/11/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1,+)',
                'b': 'D^(2,+)',
                'couplings': [
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/12/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/12/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1,+)',
                'b': 'D^(3,+)',
                'couplings': [
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/13/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/13/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1,+)',
                'b': 'D^(4,+)',
                'couplings': [
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/14/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/14/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1,+)',
                'b': 'D^(5,+)',
                'couplings': [
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/15/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/15/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1,+)',
                'b': 'D^(6,+)',
                'couplings': [
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/16/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/16/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1,+)',
                'b': 'D^(7,+)',
                'couplings': [
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/17/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/17/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1,+)',
                'b': 'D^(8,+)',
                'couplings': [
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/18/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/18/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1,+)',
                'b': 'D^(9,+)',
                'couplings': [
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/19/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/19/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/20/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/20/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2,+)',
                'b': 'D^(2,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/21/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/21/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/21/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/21/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2,+)',
                'b': 'D^(3,+)',
                'couplings': [
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/22/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/22/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/22/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/22/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2,+)',
                'b': 'D^(4,+)',
                'couplings': [
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/23/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/23/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/23/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/23/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2,+)',
                'b': 'D^(5,+)',
                'couplings': [
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/24/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/24/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/24/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/24/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2,+)',
                'b': 'D^(6,+)',
                'couplings': [
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/25/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/25/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/25/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/25/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2,+)',
                'b': 'D^(7,+)',
                'couplings': [
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/26/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/26/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/26/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/26/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2,+)',
                'b': 'D^(8,+)',
                'couplings': [
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/27/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/27/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/27/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/27/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2,+)',
                'b': 'D^(9,+)',
                'couplings': [
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/28/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/28/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/28/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/28/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/29/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/29/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/29/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/29/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3,+)',
                'b': 'D^(3,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/30/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/30/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/30/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/30/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/30/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/30/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3,+)',
                'b': 'D^(4,+)',
                'couplings': [
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/31/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/31/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/31/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/31/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/31/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/31/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3,+)',
                'b': 'D^(5,+)',
                'couplings': [
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/32/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/32/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/32/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/32/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/32/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/32/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3,+)',
                'b': 'D^(6,+)',
                'couplings': [
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/33/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/33/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/33/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/33/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/33/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/33/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3,+)',
                'b': 'D^(7,+)',
                'couplings': [
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/34/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/34/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/34/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/34/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/34/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/34/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3,+)',
                'b': 'D^(8,+)',
                'couplings': [
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/35/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/35/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/35/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/35/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/35/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/35/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3,+)',
                'b': 'D^(9,+)',
                'couplings': [
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/36/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/36/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/36/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/36/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/36/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/36/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/37/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/37/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/37/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/37/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/37/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/37/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4,+)',
                'b': 'D^(4,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/38/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/38/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/38/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/38/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/38/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/38/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/38/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/38/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4,+)',
                'b': 'D^(5,+)',
                'couplings': [
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/39/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/39/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/39/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/39/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/39/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/39/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/39/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/39/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4,+)',
                'b': 'D^(6,+)',
                'couplings': [
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/40/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/40/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/40/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/40/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/40/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/40/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/40/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/40/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4,+)',
                'b': 'D^(7,+)',
                'couplings': [
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/41/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/41/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/41/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/41/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/41/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/41/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/41/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/41/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4,+)',
                'b': 'D^(8,+)',
                'couplings': [
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/42/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/42/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/42/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/42/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/42/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/42/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/42/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/42/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4,+)',
                'b': 'D^(9,+)',
                'couplings': [
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/43/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/43/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/43/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/43/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/43/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/43/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/43/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/43/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/44/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/44/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/44/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/44/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/44/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/44/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/44/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/44/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5,+)',
                'b': 'D^(5,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/45/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5,+)',
                'b': 'D^(6,+)',
                'couplings': [
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/46/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5,+)',
                'b': 'D^(7,+)',
                'couplings': [
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/47/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5,+)',
                'b': 'D^(8,+)',
                'couplings': [
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/48/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5,+)',
                'b': 'D^(9,+)',
                'couplings': [
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/49/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/50/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(6,+)',
                'b': 'D^(6,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/51/couplings/12',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(6,+)',
                'b': 'D^(7,+)',
                'couplings': [
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/52/couplings/12',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(6,+)',
                'b': 'D^(8,+)',
                'couplings': [
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/53/couplings/12',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(6,+)',
                'b': 'D^(9,+)',
                'couplings': [
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/54/couplings/12',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(6,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/55/couplings/12',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(7,+)',
                'b': 'D^(7,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/56/couplings/14',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(7,+)',
                'b': 'D^(8,+)',
                'couplings': [
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/57/couplings/14',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(7,+)',
                'b': 'D^(9,+)',
                'couplings': [
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/58/couplings/14',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(7,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/59/couplings/14',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(8,+)',
                'b': 'D^(8,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/60/couplings/16',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(8,+)',
                'b': 'D^(9,+)',
                'couplings': [
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/61/couplings/16',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(8,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(18,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/62/couplings/16',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(9,+)',
                'b': 'D^(9,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/16',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/17',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(18,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/63/couplings/18',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(9,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/16',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(18,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/17',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(19,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/64/couplings/18',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(10,+)',
                'b': 'D^(10,+)',
                'couplings': [
                    {
                        'c': 'D^(0,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/16',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/17',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(18,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/18',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(19,+)',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/19',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(20,+)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/O3#/clebsch_gordan/products/65/couplings/20',
                        'separation': 'unique'
                    }
                ]
            }
        ],
        'rules': [
            "D^(J1) (x) D^(J2) = sum_{J=|J1-J2|}^{J1+J2} D^(J), each J once; the table lists J1 <= J2 <= 10 in the order of volume I's (rotation/O3, CONVENTIONS.md 10.6)",
            "every coupling is volume I's Condon-Shortley block C by a pointer, with the phase 1 when J1 + J2 - J is even and i when it is odd: <J1 -m1 J2 -m2 | J -M> = (-1)^(J1+J2-J) <J1 m1 J2 m2 | J M> gives (N (x) N) C = (-1)^(J1+J2-J) C N, N = (-1)^m in the row of m and the column of -m, time reversal on the kets (CONVENTIONS.md 31.1 and 37.2)",
            "O(3)1' only: the coefficients do not depend on the parities; the table lists p1 = p2 = +1, as volume I's, and c has the parity p1 p2"
        ]
    },
    'corepresentation_table': {
        'characters': [
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        },
                        {
                            'cos': Rational(2,1),
                            'harmonic': {
                                'coefficient': 1,
                                'constant': 0,
                                'index_symbol': 'k',
                                'sum': {
                                    'from': {'coefficient': 0, 'constant': 1},
                                    'symbol': 'k',
                                    'to': {'coefficient': 1, 'constant': 0, 'index_symbol': 'J'}
                                }
                            },
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        },
                        {
                            'cos': Rational(2,1),
                            'harmonic': {
                                'coefficient': 1,
                                'constant': 0,
                                'index_symbol': 'k',
                                'sum': {
                                    'from': {'coefficient': 0, 'constant': 1},
                                    'symbol': 'k',
                                    'to': {'coefficient': 1, 'constant': 0, 'index_symbol': 'J'}
                                }
                            },
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                }
            },
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        },
                        {
                            'cos': Rational(2,1),
                            'harmonic': {
                                'coefficient': 1,
                                'constant': 0,
                                'index_symbol': 'k',
                                'sum': {
                                    'from': {'coefficient': 0, 'constant': 1},
                                    'symbol': 'k',
                                    'to': {'coefficient': 1, 'constant': 0, 'index_symbol': 'J'}
                                }
                            },
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 0, 'constant': 0},
                            'sin': Rational(0,1)
                        },
                        {
                            'cos': Rational(-2,1),
                            'harmonic': {
                                'coefficient': 1,
                                'constant': 0,
                                'index_symbol': 'k',
                                'sum': {
                                    'from': {'coefficient': 0, 'constant': 1},
                                    'symbol': 'k',
                                    'to': {'coefficient': 1, 'constant': 0, 'index_symbol': 'J'}
                                }
                            },
                            'sin': Rational(0,1)
                        }
                    ],
                    'var': 'phi'
                }
            }
        ],
        'classes': [
            {'component': 'Cphi', 't0': [0, 1], 't1': [1, 2]},
            {'component': 'iCphi', 't0': [0, 1], 't1': [1, 2]}
        ],
        'rows': [['Dg'], ['Du']]
    },
    'corepresentations': [
        {
            'N': {'antidiag': '(-1)^m, m = J, ..., -J', 'form': 'anti-diagonal'},
            'case': 'a',
            'family': 'Dg',
            'index': 'J'
        },
        {
            'N': {'antidiag': '(-1)^m, m = J, ..., -J', 'form': 'anti-diagonal'},
            'case': 'a',
            'family': 'Du',
            'index': 'J'
        }
    ],
    'domain': 'continuous',
    'fusion': {
        'condition_grammar': ['always'],
        'corepresentations': ['Dg', 'Du'],
        'index_grammar': ['J1', 'J2', 'J', '|J1-J2|', 'J1+J2', '0', '1', '2J', '2J-1'],
        'index_symbols': {'a': 'J1', 'b': 'J2', 'square': 'J'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'Dg', 'index': 'J1'},
                'b': {'corepresentation': 'Dg', 'index': 'J2'},
                'condition': 'always',
                'terms': [
                    {
                        'corepresentation': 'Dg',
                        'index_range': {'from': '|J1-J2|', 'step': 1, 'symbol': 'J', 'to': 'J1+J2'},
                        'multiplicity': 1
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Dg', 'index': 'J1'},
                'b': {'corepresentation': 'Du', 'index': 'J2'},
                'condition': 'always',
                'terms': [
                    {
                        'corepresentation': 'Du',
                        'index_range': {'from': '|J1-J2|', 'step': 1, 'symbol': 'J', 'to': 'J1+J2'},
                        'multiplicity': 1
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Du', 'index': 'J1'},
                'b': {'corepresentation': 'Du', 'index': 'J2'},
                'condition': 'always',
                'terms': [
                    {
                        'corepresentation': 'Dg',
                        'index_range': {'from': '|J1-J2|', 'step': 1, 'symbol': 'J', 'to': 'J1+J2'},
                        'multiplicity': 1
                    }
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/O3#',
        'abstract_type': 'SO(3) x Z_2 x Z_2',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'O(3) x Z_2^T'}],
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "C_i1'"
        },
        'gap_smallgroup_id': 'rotation/O3#/group/gap_smallgroup_id',
        'hermann_mauguin': "infinfm1'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/SO3#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/O3#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/O3#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/O3#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 1, 'symbol': "O(3)1'"},
        'preimage': 'magnetic-double/2O3-1p#',
        'symbol': "O(3)1'",
        'symmetry_number': 'rotation/O3#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/O3#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'corepresentation': 'Dg',
                'index': 'J',
                'instances': [
                    {'J': 0, 'dim': 1, 'hilbert_series': {'denominator': [1], 'numerator': [1]}},
                    {'J': 1, 'dim': 3, 'hilbert_series': {'denominator': [2], 'numerator': [1]}},
                    {'J': 2, 'dim': 5, 'hilbert_series': {'denominator': [2, 3], 'numerator': [1]}},
                    {
                        'J': 3,
                        'dim': 7,
                        'hilbert_series': {
                            'denominator': [2, 4, 6, 10],
                            'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                        }
                    },
                    {
                        'J': 4,
                        'dim': 9,
                        'hilbert_series': {
                            'denominator': [2, 3, 4, 5, 6, 7],
                            'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                        }
                    }
                ]
            },
            {
                'case': 'a',
                'corepresentation': 'Du',
                'index': 'J',
                'instances': [
                    {'J': 0, 'dim': 1, 'hilbert_series': {'denominator': [2], 'numerator': [1]}},
                    {'J': 1, 'dim': 3, 'hilbert_series': {'denominator': [2], 'numerator': [1]}},
                    {'J': 2, 'dim': 5, 'hilbert_series': {'denominator': [2, 6], 'numerator': [1]}},
                    {
                        'J': 3,
                        'dim': 7,
                        'hilbert_series': {'denominator': [2, 4, 6, 10], 'numerator': [1]}
                    },
                    {
                        'J': 4,
                        'dim': 9,
                        'hilbert_series': {
                            'denominator': [2, 4, 6, 6, 10, 14],
                            'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 2, 0, 1, 0, 2, 0, 3, 0, 2, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
                        }
                    }
                ]
            }
        ],
        'every_rank': {'electric': '1 for J = 0', 'electric-toroidal': '0'},
        'multipoles': [
            {'J': 0, 'kind': 'electric', 'multiplicity': 1},
            {'J': 1, 'kind': 'electric', 'multiplicity': 0},
            {'J': 2, 'kind': 'electric', 'multiplicity': 0},
            {'J': 3, 'kind': 'electric', 'multiplicity': 0},
            {'J': 4, 'kind': 'electric', 'multiplicity': 0},
            {'J': 0, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 1, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 2, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 3, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 4, 'kind': 'electric-toroidal', 'multiplicity': 0}
        ],
        'rings': {
            'axial_even': 'rotation/SO3#/invariants',
            'axial_odd': 'rotation/O3#/invariants',
            'polar_even': 'rotation/O3#/invariants',
            'polar_odd': 'rotation/O3#/invariants'
        },
        'two_vectors': {
            'counts': 'rotation/O3#/invariants/vector_pairs/1/counts',
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': 'rotation/O3#/invariants/vector_pairs/1/polynomials'
        },
        'vector_pairs': [
            {
                'counts': 'rotation/O3#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/O3#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/O3#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': 'rotation/O3#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/O3#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/O3#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/O3#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/O3#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/O3#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/O3#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/O3#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': 'rotation/O3#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/O3#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/O3#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': 'rotation/O3#/invariants/vector_pairs/1/counts',
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': 'rotation/O3#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/O3#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/O3#/invariants/vector_pairs/2/polynomials'
            }
        ]
    },
    'level_couplings': {
        'condition_grammar': ['always', 'K even', 'K odd', 'K <= 2J', 'K > 2J'],
        'families': [
            {
                'case': 'a',
                'family': 'Dg',
                'from': '0',
                'index': 'J',
                'kramers': False,
                'rules': {
                    'electric': [
                        {'condition': 'K even, K <= 2J', 'count': 1},
                        {'condition': 'K even, K > 2J', 'count': 0},
                        {'condition': 'K odd', 'count': 0}
                    ],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [
                        {'condition': 'K even', 'count': 0},
                        {'condition': 'K odd, K <= 2J', 'count': 1},
                        {'condition': 'K odd, K > 2J', 'count': 0}
                    ],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            },
            {
                'case': 'a',
                'family': 'Du',
                'from': '0',
                'index': 'J',
                'kramers': False,
                'rules': {
                    'electric': [
                        {'condition': 'K even, K <= 2J', 'count': 1},
                        {'condition': 'K even, K > 2J', 'count': 0},
                        {'condition': 'K odd', 'count': 0}
                    ],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [
                        {'condition': 'K even', 'count': 0},
                        {'condition': 'K odd, K <= 2J', 'count': 1},
                        {'condition': 'K odd, K > 2J', 'count': 0}
                    ],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            }
        ],
        'file': 'data/level_couplings/O3-1p.json.gz',
        'levels': [
            {
                'alias': 'S_g',
                'case': 'a',
                'dimension': 1,
                'index': '0',
                'kramers': False,
                'level': 'Dg',
                'operators': {
                    'even': [{'corepresentation': 'Dg', 'index': '0', 'multiplicity': 1}],
                    'odd': []
                },
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 0]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'P_g',
                'case': 'a',
                'dimension': 3,
                'index': '1',
                'kramers': False,
                'level': 'Dg',
                'operators': {
                    'even': [
                        {'corepresentation': 'Dg', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Dg', 'index': '1', 'multiplicity': 1}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 0]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'D_g',
                'case': 'a',
                'dimension': 5,
                'index': '2',
                'kramers': False,
                'level': 'Dg',
                'operators': {
                    'even': [
                        {'corepresentation': 'Dg', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '4', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Dg', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'F_g',
                'case': 'a',
                'dimension': 7,
                'index': '3',
                'kramers': False,
                'level': 'Dg',
                'operators': {
                    'even': [
                        {'corepresentation': 'Dg', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '4', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '6', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Dg', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '3', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '5', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'G_g',
                'case': 'a',
                'dimension': 9,
                'index': '4',
                'kramers': False,
                'level': 'Dg',
                'operators': {
                    'even': [
                        {'corepresentation': 'Dg', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '4', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '6', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '8', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Dg', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '3', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '5', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '7', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'S_u',
                'case': 'a',
                'dimension': 1,
                'index': '0',
                'kramers': False,
                'level': 'Du',
                'operators': {
                    'even': [{'corepresentation': 'Dg', 'index': '0', 'multiplicity': 1}],
                    'odd': []
                },
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 0]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'P_u',
                'case': 'a',
                'dimension': 3,
                'index': '1',
                'kramers': False,
                'level': 'Du',
                'operators': {
                    'even': [
                        {'corepresentation': 'Dg', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '2', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'Dg', 'index': '1', 'multiplicity': 1}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 0]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'D_u',
                'case': 'a',
                'dimension': 5,
                'index': '2',
                'kramers': False,
                'level': 'Du',
                'operators': {
                    'even': [
                        {'corepresentation': 'Dg', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '4', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Dg', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'F_u',
                'case': 'a',
                'dimension': 7,
                'index': '3',
                'kramers': False,
                'level': 'Du',
                'operators': {
                    'even': [
                        {'corepresentation': 'Dg', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '4', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '6', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Dg', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '3', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '5', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'G_u',
                'case': 'a',
                'dimension': 9,
                'index': '4',
                'kramers': False,
                'level': 'Du',
                'operators': {
                    'even': [
                        {'corepresentation': 'Dg', 'index': '0', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '2', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '4', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '6', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '8', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Dg', 'index': '1', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '3', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '5', 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': '7', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            }
        ],
        'symbols': {'index': 'J', 'rank': 'K'}
    },
    'schema': 'point-group-atlas/magnetic/group-continuous/1',
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            [{'corepresentation': 'Dg', 'index': 0, 'multiplicity': 1}],
            [{'corepresentation': 'Dg', 'index': 1, 'multiplicity': 1}],
            [{'corepresentation': 'Dg', 'index': 2, 'multiplicity': 1}],
            [{'corepresentation': 'Dg', 'index': 3, 'multiplicity': 1}],
            [{'corepresentation': 'Dg', 'index': 4, 'multiplicity': 1}],
            [{'corepresentation': 'Dg', 'index': 5, 'multiplicity': 1}],
            [{'corepresentation': 'Dg', 'index': 6, 'multiplicity': 1}]
        ],
        'rule': "D^(J,p) | O(3)1' = D^(J,p)",
        'u': [
            [{'corepresentation': 'Du', 'index': 0, 'multiplicity': 1}],
            [{'corepresentation': 'Du', 'index': 1, 'multiplicity': 1}],
            [{'corepresentation': 'Du', 'index': 2, 'multiplicity': 1}],
            [{'corepresentation': 'Du', 'index': 3, 'multiplicity': 1}],
            [{'corepresentation': 'Du', 'index': 4, 'multiplicity': 1}],
            [{'corepresentation': 'Du', 'index': 5, 'multiplicity': 1}],
            [{'corepresentation': 'Du', 'index': 6, 'multiplicity': 1}]
        ]
    },
    'subduction_o3': 'rotation/O3#/subduction_o3',
    'subgroup_classes': {
        'classes': 'rotation/O3#/subgroup_classes',
        'continuous': [
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Cinf#',
                'symbol': 'C_inf'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinf-1p#',
                'symbol': "C_inf1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Cinfh#',
                'symbol': 'C_infh'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinfh-1p#',
                'symbol': "C_infh1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinfh-Cinf#',
                'symbol': 'C_infh(C_inf)'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Cinfv#',
                'symbol': 'C_infv'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinfv-1p#',
                'symbol': "C_infv1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Cinfv-Cinf#',
                'symbol': 'C_infv(C_inf)'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Dinf#',
                'symbol': 'D_inf'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinf-1p#',
                'symbol': "D_inf1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinf-Cinf#',
                'symbol': 'D_inf(C_inf)'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/Dinfh#',
                'symbol': 'D_infh'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinfh-1p#',
                'symbol': "D_infh1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinfh-Dinf#',
                'symbol': 'D_infh(D_inf)'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinfh-Cinfh#',
                'symbol': 'D_infh(C_infh)'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/Dinfh-Cinfv#',
                'symbol': 'D_infh(C_infv)'
            },
            {
                'centralizer': "C_i1'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "O(3)1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/SO3#',
                'symbol': 'SO(3)'
            },
            {
                'centralizer': "C_i1'",
                'class_size': 1,
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "O(3)1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/SO3-1p#',
                'symbol': "SO(3)1'"
            },
            {
                'centralizer': "C_i1'",
                'class_size': 1,
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "O(3)1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'rotation/O3#',
                'symbol': 'O(3)'
            },
            {
                'centralizer': "C_i1'",
                'class_size': 1,
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "O(3)1'",
                'order': {'reason': 'continuous-group', 'value': None},
                'record': 'magnetic/O3-SO3#',
                'symbol': 'O(3)(SO(3))'
            }
        ],
        'edges': [
            {'lower': 'Cinf', 'upper': 'Cinf-1p'},
            {'lower': 'Cinf', 'upper': 'Cinfh'},
            {'lower': 'Cinf-1p', 'upper': 'Cinfh-1p'},
            {'lower': 'Cinfh', 'upper': 'Cinfh-1p'},
            {'lower': 'Cinfh-Cinf', 'upper': 'Cinfh-1p'},
            {'lower': 'Cinf', 'upper': 'Cinfh-Cinf'},
            {'lower': 'Cinf', 'upper': 'Cinfv'},
            {'lower': 'Cinf-1p', 'upper': 'Cinfv-1p'},
            {'lower': 'Cinfv', 'upper': 'Cinfv-1p'},
            {'lower': 'Cinfv-Cinf', 'upper': 'Cinfv-1p'},
            {'lower': 'Cinf', 'upper': 'Cinfv-Cinf'},
            {'lower': 'Cinf', 'upper': 'Dinf'},
            {'lower': 'Cinf-1p', 'upper': 'Dinf-1p'},
            {'lower': 'Dinf', 'upper': 'Dinf-1p'},
            {'lower': 'Dinf-Cinf', 'upper': 'Dinf-1p'},
            {'lower': 'Cinf', 'upper': 'Dinf-Cinf'},
            {'lower': 'Cinfh', 'upper': 'Dinfh'},
            {'lower': 'Cinfv', 'upper': 'Dinfh'},
            {'lower': 'Dinf', 'upper': 'Dinfh'},
            {'lower': 'Cinfh-1p', 'upper': 'Dinfh-1p'},
            {'lower': 'Cinfv-1p', 'upper': 'Dinfh-1p'},
            {'lower': 'Dinf-1p', 'upper': 'Dinfh-1p'},
            {'lower': 'Dinfh', 'upper': 'Dinfh-1p'},
            {'lower': 'Dinfh-Dinf', 'upper': 'Dinfh-1p'},
            {'lower': 'Dinfh-Cinfh', 'upper': 'Dinfh-1p'},
            {'lower': 'Dinfh-Cinfv', 'upper': 'Dinfh-1p'},
            {'lower': 'Cinfh-Cinf', 'upper': 'Dinfh-Dinf'},
            {'lower': 'Cinfv-Cinf', 'upper': 'Dinfh-Dinf'},
            {'lower': 'Dinf', 'upper': 'Dinfh-Dinf'},
            {'lower': 'Cinfh', 'upper': 'Dinfh-Cinfh'},
            {'lower': 'Cinfv-Cinf', 'upper': 'Dinfh-Cinfh'},
            {'lower': 'Dinf-Cinf', 'upper': 'Dinfh-Cinfh'},
            {'lower': 'Cinfh-Cinf', 'upper': 'Dinfh-Cinfv'},
            {'lower': 'Cinfv', 'upper': 'Dinfh-Cinfv'},
            {'lower': 'Dinf-Cinf', 'upper': 'Dinfh-Cinfv'},
            {'lower': 'Dinf', 'upper': 'SO3'},
            {'lower': 'Dinf-1p', 'upper': 'SO3-1p'},
            {'lower': 'SO3', 'upper': 'SO3-1p'},
            {'lower': 'Dinfh', 'upper': 'O3'},
            {'lower': 'SO3', 'upper': 'O3'},
            {'lower': 'Dinfh-Dinf', 'upper': 'O3-SO3'},
            {'lower': 'SO3', 'upper': 'O3-SO3'},
            {'lower': 'Dinfh-1p', 'upper': 'O3-1p'},
            {'lower': 'SO3-1p', 'upper': 'O3-1p'},
            {'lower': 'O3', 'upper': 'O3-1p'},
            {'lower': 'O3-SO3', 'upper': 'O3-1p'}
        ],
        'finite': [
            {
                'centralizer': "O(3)1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "O(3)1'",
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': "O(3)1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "O(3)1'",
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 3,
                'record': 'rotation/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'magnetic/C3-1p#',
                'symbol': "C_31'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'rotation/C4#',
                'symbol': 'C_4'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C4-1p#',
                'symbol': "C_41'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C4-C2#',
                'symbol': 'C_4(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 5,
                'record': 'rotation/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'magnetic/C5-1p#',
                'symbol': "C_51'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'rotation/C6#',
                'symbol': 'C_6'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C6-1p#',
                'symbol': "C_61'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'magnetic/C6-C3#',
                'symbol': 'C_6(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 7,
                'record': 'rotation/C7#',
                'symbol': 'C_7'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 14,
                'record': 'magnetic/C7-1p#',
                'symbol': "C_71'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'rotation/C8#',
                'symbol': 'C_8'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/C8-1p#',
                'symbol': "C_81'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C8-C4#',
                'symbol': 'C_8(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 9,
                'record': 'rotation/C9#',
                'symbol': 'C_9'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 18,
                'record': 'magnetic/C9-1p#',
                'symbol': "C_91'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'rotation/C10#',
                'symbol': 'C_10'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/C10-1p#',
                'symbol': "C_101'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'magnetic/C10-C5#',
                'symbol': 'C_10(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 11,
                'record': 'rotation/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 22,
                'record': 'magnetic/C11-1p#',
                'symbol': "C_111'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'rotation/C12#',
                'symbol': 'C_12'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/C12-1p#',
                'symbol': "C_121'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C12-C6#',
                'symbol': 'C_12(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "O(3)1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': True,
                'normalizer': "O(3)1'",
                'order': 2,
                'record': 'rotation/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': "O(3)1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': True,
                'normalizer': "O(3)1'",
                'order': 4,
                'record': 'magnetic/S2-1p#',
                'symbol': "S_21'"
            },
            {
                'centralizer': "O(3)1'",
                'class_size': 1,
                'group': {'N': 1, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': True,
                'normalizer': "O(3)1'",
                'order': 2,
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'rotation/S4#',
                'symbol': 'S_4'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/S4-1p#',
                'symbol': "S_41'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/S4-C2#',
                'symbol': 'S_4(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'rotation/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/S6-1p#',
                'symbol': "S_61'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'magnetic/S6-C3#',
                'symbol': 'S_6(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'rotation/S8#',
                'symbol': 'S_8'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/S8-1p#',
                'symbol': "S_81'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/S8-C4#',
                'symbol': 'S_8(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'rotation/S10#',
                'symbol': 'S_10'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/S10-1p#',
                'symbol': "S_101'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'magnetic/S10-C5#',
                'symbol': 'S_10(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'rotation/S12#',
                'symbol': 'S_12'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/S12-1p#',
                'symbol': "S_121'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/S12-C6#',
                'symbol': 'S_12(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 14,
                'record': 'rotation/S14#',
                'symbol': 'S_14'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 28,
                'record': 'magnetic/S14-1p#',
                'symbol': "S_141'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 14,
                'record': 'magnetic/S14-C7#',
                'symbol': 'S_14(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'rotation/S16#',
                'symbol': 'S_16'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 32,
                'record': 'magnetic/S16-1p#',
                'symbol': "S_161'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/S16-C8#',
                'symbol': 'S_16(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 18,
                'record': 'rotation/S18#',
                'symbol': 'S_18'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 36,
                'record': 'magnetic/S18-1p#',
                'symbol': "S_181'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 18,
                'record': 'magnetic/S18-C9#',
                'symbol': 'S_18(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'rotation/S20#',
                'symbol': 'S_20'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 40,
                'record': 'magnetic/S20-1p#',
                'symbol': "S_201'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/S20-C10#',
                'symbol': 'S_20(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 22,
                'record': 'rotation/S22#',
                'symbol': 'S_22'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 44,
                'record': 'magnetic/S22-1p#',
                'symbol': "S_221'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 22,
                'record': 'magnetic/S22-C11#',
                'symbol': 'S_22(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'S2n'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'rotation/S24#',
                'symbol': 'S_24'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'S2n'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 48,
                'record': 'magnetic/S24-1p#',
                'symbol': "S_241'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'S2n'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/S24-C12#',
                'symbol': 'S_24(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'N': 1, 'family': 'S2n'}
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'N': 1, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'rotation/C3h#',
                'symbol': 'C_3h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C3h-1p#',
                'symbol': "C_3h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 6,
                'record': 'magnetic/C3h-C3#',
                'symbol': 'C_3h(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'rotation/C4h#',
                'symbol': 'C_4h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/C4h-1p#',
                'symbol': "C_4h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C4h-C4#',
                'symbol': 'C_4h(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C4h-C2h#',
                'symbol': 'C_4h(C_2h)',
                'unitary': {'N': 2, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 8,
                'record': 'magnetic/C4h-S4#',
                'symbol': 'C_4h(S_4)',
                'unitary': {'N': 2, 'family': 'S2n'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'rotation/C5h#',
                'symbol': 'C_5h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/C5h-1p#',
                'symbol': "C_5h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 10,
                'record': 'magnetic/C5h-C5#',
                'symbol': 'C_5h(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'rotation/C6h#',
                'symbol': 'C_6h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/C6h-1p#',
                'symbol': "C_6h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C6h-C6#',
                'symbol': 'C_6h(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C6h-S6#',
                'symbol': 'C_6h(S_6)',
                'unitary': {'N': 3, 'family': 'S2n'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 12,
                'record': 'magnetic/C6h-C3h#',
                'symbol': 'C_6h(C_3h)',
                'unitary': {'N': 3, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 14,
                'record': 'rotation/C7h#',
                'symbol': 'C_7h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 28,
                'record': 'magnetic/C7h-1p#',
                'symbol': "C_7h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 14,
                'record': 'magnetic/C7h-C7#',
                'symbol': 'C_7h(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'rotation/C8h#',
                'symbol': 'C_8h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 32,
                'record': 'magnetic/C8h-1p#',
                'symbol': "C_8h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/C8h-C8#',
                'symbol': 'C_8h(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/C8h-C4h#',
                'symbol': 'C_8h(C_4h)',
                'unitary': {'N': 4, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 16,
                'record': 'magnetic/C8h-S8#',
                'symbol': 'C_8h(S_8)',
                'unitary': {'N': 4, 'family': 'S2n'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 18,
                'record': 'rotation/C9h#',
                'symbol': 'C_9h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 36,
                'record': 'magnetic/C9h-1p#',
                'symbol': "C_9h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 18,
                'record': 'magnetic/C9h-C9#',
                'symbol': 'C_9h(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'rotation/C10h#',
                'symbol': 'C_10h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 40,
                'record': 'magnetic/C10h-1p#',
                'symbol': "C_10h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/C10h-C10#',
                'symbol': 'C_10h(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/C10h-S10#',
                'symbol': 'C_10h(S_10)',
                'unitary': {'N': 5, 'family': 'S2n'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 20,
                'record': 'magnetic/C10h-C5h#',
                'symbol': 'C_10h(C_5h)',
                'unitary': {'N': 5, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 22,
                'record': 'rotation/C11h#',
                'symbol': 'C_11h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 44,
                'record': 'magnetic/C11h-1p#',
                'symbol': "C_11h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 22,
                'record': 'magnetic/C11h-C11#',
                'symbol': 'C_11h(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'rotation/C12h#',
                'symbol': 'C_12h'
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 48,
                'record': 'magnetic/C12h-1p#',
                'symbol': "C_12h1'"
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/C12h-C12#',
                'symbol': 'C_12h(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/C12h-C6h#',
                'symbol': 'C_12h(C_6h)',
                'unitary': {'N': 6, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 24,
                'record': 'magnetic/C12h-S12#',
                'symbol': 'C_12h(S_12)',
                'unitary': {'N': 6, 'family': 'S2n'}
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': "D_infh1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 1, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_infh1'",
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_2h1'",
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'N': 1, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 6,
                'record': 'rotation/C3v#',
                'symbol': 'C_3v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/C3v-1p#',
                'symbol': "C_3v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 6,
                'record': 'magnetic/C3v-C3#',
                'symbol': 'C_3v(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 8,
                'record': 'rotation/C4v#',
                'symbol': 'C_4v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/C4v-1p#',
                'symbol': "C_4v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 8,
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/C4v-C2v#',
                'symbol': 'C_4v(C_2v)',
                'unitary': {'N': 2, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 10,
                'record': 'rotation/C5v#',
                'symbol': 'C_5v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/C5v-1p#',
                'symbol': "C_5v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 10,
                'record': 'magnetic/C5v-C5#',
                'symbol': 'C_5v(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 12,
                'record': 'rotation/C6v#',
                'symbol': 'C_6v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/C6v-1p#',
                'symbol': "C_6v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 12,
                'record': 'magnetic/C6v-C6#',
                'symbol': 'C_6v(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/C6v-C3v#',
                'symbol': 'C_6v(C_3v)',
                'unitary': {'N': 3, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 14,
                'record': 'rotation/C7v#',
                'symbol': 'C_7v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/C7v-1p#',
                'symbol': "C_7v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 14,
                'record': 'magnetic/C7v-C7#',
                'symbol': 'C_7v(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 16,
                'record': 'rotation/C8v#',
                'symbol': 'C_8v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/C8v-1p#',
                'symbol': "C_8v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 16,
                'record': 'magnetic/C8v-C8#',
                'symbol': 'C_8v(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/C8v-C4v#',
                'symbol': 'C_8v(C_4v)',
                'unitary': {'N': 4, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 18,
                'record': 'rotation/C9v#',
                'symbol': 'C_9v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/C9v-1p#',
                'symbol': "C_9v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 18,
                'record': 'magnetic/C9v-C9#',
                'symbol': 'C_9v(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 20,
                'record': 'rotation/C10v#',
                'symbol': 'C_10v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/C10v-1p#',
                'symbol': "C_10v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 20,
                'record': 'magnetic/C10v-C10#',
                'symbol': 'C_10v(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/C10v-C5v#',
                'symbol': 'C_10v(C_5v)',
                'unitary': {'N': 5, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 22,
                'record': 'rotation/C11v#',
                'symbol': 'C_11v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/C11v-1p#',
                'symbol': "C_11v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 22,
                'record': 'magnetic/C11v-C11#',
                'symbol': 'C_11v(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 24,
                'record': 'rotation/C12v#',
                'symbol': 'C_12v'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/C12v-1p#',
                'symbol': "C_12v1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 24,
                'record': 'magnetic/C12v-C12#',
                'symbol': 'C_12v(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Cnv'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/C12v-C6v#',
                'symbol': 'C_12v(C_6v)',
                'unitary': {'N': 6, 'family': 'Cnv'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 4,
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 8,
                'record': 'magnetic/D2-1p#',
                'symbol': "D_21'"
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 6,
                'record': 'rotation/D3#',
                'symbol': 'D_3'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3-1p#',
                'symbol': "D_31'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 6,
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 8,
                'record': 'rotation/D4#',
                'symbol': 'D_4'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4-1p#',
                'symbol': "D_41'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 8,
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D4-D2#',
                'symbol': 'D_4(D_2)',
                'unitary': {'N': 2, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 10,
                'record': 'rotation/D5#',
                'symbol': 'D_5'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5-1p#',
                'symbol': "D_51'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 10,
                'record': 'magnetic/D5-C5#',
                'symbol': 'D_5(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 12,
                'record': 'rotation/D6#',
                'symbol': 'D_6'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6-1p#',
                'symbol': "D_61'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 12,
                'record': 'magnetic/D6-C6#',
                'symbol': 'D_6(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D6-D3#',
                'symbol': 'D_6(D_3)',
                'unitary': {'N': 3, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 14,
                'record': 'rotation/D7#',
                'symbol': 'D_7'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7-1p#',
                'symbol': "D_71'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 14,
                'record': 'magnetic/D7-C7#',
                'symbol': 'D_7(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 16,
                'record': 'rotation/D8#',
                'symbol': 'D_8'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8-1p#',
                'symbol': "D_81'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 16,
                'record': 'magnetic/D8-C8#',
                'symbol': 'D_8(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D8-D4#',
                'symbol': 'D_8(D_4)',
                'unitary': {'N': 4, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 18,
                'record': 'rotation/D9#',
                'symbol': 'D_9'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9-1p#',
                'symbol': "D_91'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 18,
                'record': 'magnetic/D9-C9#',
                'symbol': 'D_9(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 20,
                'record': 'rotation/D10#',
                'symbol': 'D_10'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10-1p#',
                'symbol': "D_101'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 20,
                'record': 'magnetic/D10-C10#',
                'symbol': 'D_10(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D10-D5#',
                'symbol': 'D_10(D_5)',
                'unitary': {'N': 5, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 22,
                'record': 'rotation/D11#',
                'symbol': 'D_11'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11-1p#',
                'symbol': "D_111'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 22,
                'record': 'magnetic/D11-C11#',
                'symbol': 'D_11(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dn'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 24,
                'record': 'rotation/D12#',
                'symbol': 'D_12'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dn'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12-1p#',
                'symbol': "D_121'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 24,
                'record': 'magnetic/D12-C12#',
                'symbol': 'D_12(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dn'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D12-D6#',
                'symbol': 'D_12(D_6)',
                'unitary': {'N': 6, 'family': 'Dn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 8,
                'record': 'rotation/D2h#',
                'symbol': 'D_2h'
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 16,
                'record': 'magnetic/D2h-1p#',
                'symbol': "D_2h1'"
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 8,
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'N': 2, 'family': 'Dn'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'N': 2, 'family': 'Cnh'}
            },
            {
                'centralizer': "D_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'N': 2, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'rotation/D3h#',
                'symbol': 'D_3h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 24,
                'record': 'magnetic/D3h-1p#',
                'symbol': "D_3h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3h-D3#',
                'symbol': 'D_3h(D_3)',
                'unitary': {'N': 3, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3h-C3h#',
                'symbol': 'D_3h(C_3h)',
                'unitary': {'N': 3, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3h-C3v#',
                'symbol': 'D_3h(C_3v)',
                'unitary': {'N': 3, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'rotation/D4h#',
                'symbol': 'D_4h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 32,
                'record': 'magnetic/D4h-1p#',
                'symbol': "D_4h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4h-D4#',
                'symbol': 'D_4h(D_4)',
                'unitary': {'N': 4, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4h-C4h#',
                'symbol': 'D_4h(C_4h)',
                'unitary': {'N': 4, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4h-C4v#',
                'symbol': 'D_4h(C_4v)',
                'unitary': {'N': 4, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 16,
                'record': 'magnetic/D4h-D2h#',
                'symbol': 'D_4h(D_2h)',
                'unitary': {'N': 2, 'family': 'Dnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 16,
                'record': 'magnetic/D4h-D2d#',
                'symbol': 'D_4h(D_2d)',
                'unitary': {'N': 2, 'family': 'Dnd'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'rotation/D5h#',
                'symbol': 'D_5h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 40,
                'record': 'magnetic/D5h-1p#',
                'symbol': "D_5h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5h-D5#',
                'symbol': 'D_5h(D_5)',
                'unitary': {'N': 5, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5h-C5h#',
                'symbol': 'D_5h(C_5h)',
                'unitary': {'N': 5, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5h-C5v#',
                'symbol': 'D_5h(C_5v)',
                'unitary': {'N': 5, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'rotation/D6h#',
                'symbol': 'D_6h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 48,
                'record': 'magnetic/D6h-1p#',
                'symbol': "D_6h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6h-D6#',
                'symbol': 'D_6h(D_6)',
                'unitary': {'N': 6, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6h-C6h#',
                'symbol': 'D_6h(C_6h)',
                'unitary': {'N': 6, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6h-C6v#',
                'symbol': 'D_6h(C_6v)',
                'unitary': {'N': 6, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 24,
                'record': 'magnetic/D6h-D3d#',
                'symbol': 'D_6h(D_3d)',
                'unitary': {'N': 3, 'family': 'Dnd'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 24,
                'record': 'magnetic/D6h-D3h#',
                'symbol': 'D_6h(D_3h)',
                'unitary': {'N': 3, 'family': 'Dnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'rotation/D7h#',
                'symbol': 'D_7h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 56,
                'record': 'magnetic/D7h-1p#',
                'symbol': "D_7h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7h-D7#',
                'symbol': 'D_7h(D_7)',
                'unitary': {'N': 7, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7h-C7h#',
                'symbol': 'D_7h(C_7h)',
                'unitary': {'N': 7, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7h-C7v#',
                'symbol': 'D_7h(C_7v)',
                'unitary': {'N': 7, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'rotation/D8h#',
                'symbol': 'D_8h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 64,
                'record': 'magnetic/D8h-1p#',
                'symbol': "D_8h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8h-D8#',
                'symbol': 'D_8h(D_8)',
                'unitary': {'N': 8, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8h-C8h#',
                'symbol': 'D_8h(C_8h)',
                'unitary': {'N': 8, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8h-C8v#',
                'symbol': 'D_8h(C_8v)',
                'unitary': {'N': 8, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 32,
                'record': 'magnetic/D8h-D4h#',
                'symbol': 'D_8h(D_4h)',
                'unitary': {'N': 4, 'family': 'Dnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 32,
                'record': 'magnetic/D8h-D4d#',
                'symbol': 'D_8h(D_4d)',
                'unitary': {'N': 4, 'family': 'Dnd'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'rotation/D9h#',
                'symbol': 'D_9h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 72,
                'record': 'magnetic/D9h-1p#',
                'symbol': "D_9h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9h-D9#',
                'symbol': 'D_9h(D_9)',
                'unitary': {'N': 9, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9h-C9h#',
                'symbol': 'D_9h(C_9h)',
                'unitary': {'N': 9, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9h-C9v#',
                'symbol': 'D_9h(C_9v)',
                'unitary': {'N': 9, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'rotation/D10h#',
                'symbol': 'D_10h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 80,
                'record': 'magnetic/D10h-1p#',
                'symbol': "D_10h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10h-D10#',
                'symbol': 'D_10h(D_10)',
                'unitary': {'N': 10, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10h-C10h#',
                'symbol': 'D_10h(C_10h)',
                'unitary': {'N': 10, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10h-C10v#',
                'symbol': 'D_10h(C_10v)',
                'unitary': {'N': 10, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 40,
                'record': 'magnetic/D10h-D5d#',
                'symbol': 'D_10h(D_5d)',
                'unitary': {'N': 5, 'family': 'Dnd'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 40,
                'record': 'magnetic/D10h-D5h#',
                'symbol': 'D_10h(D_5h)',
                'unitary': {'N': 5, 'family': 'Dnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'rotation/D11h#',
                'symbol': 'D_11h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 88,
                'record': 'magnetic/D11h-1p#',
                'symbol': "D_11h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11h-D11#',
                'symbol': 'D_11h(D_11)',
                'unitary': {'N': 11, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11h-C11h#',
                'symbol': 'D_11h(C_11h)',
                'unitary': {'N': 11, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11h-C11v#',
                'symbol': 'D_11h(C_11v)',
                'unitary': {'N': 11, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'rotation/D12h#',
                'symbol': 'D_12h'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 96,
                'record': 'magnetic/D12h-1p#',
                'symbol': "D_12h1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12h-D12#',
                'symbol': 'D_12h(D_12)',
                'unitary': {'N': 12, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12h-C12h#',
                'symbol': 'D_12h(C_12h)',
                'unitary': {'N': 12, 'family': 'Cnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12h-C12v#',
                'symbol': 'D_12h(C_12v)',
                'unitary': {'N': 12, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 48,
                'record': 'magnetic/D12h-D6h#',
                'symbol': 'D_12h(D_6h)',
                'unitary': {'N': 6, 'family': 'Dnh'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnh'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 48,
                'record': 'magnetic/D12h-D6d#',
                'symbol': 'D_12h(D_6d)',
                'unitary': {'N': 6, 'family': 'Dnd'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'rotation/D2d#',
                'symbol': 'D_2d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 16,
                'record': 'magnetic/D2d-1p#',
                'symbol': "D_2d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2d-D2#',
                'symbol': 'D_2d(D_2)',
                'unitary': {'N': 2, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'N': 2, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 2, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_4h1'",
                'order': 8,
                'record': 'magnetic/D2d-C2v#',
                'symbol': 'D_2d(C_2v)',
                'unitary': {'N': 2, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'rotation/D3d#',
                'symbol': 'D_3d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 24,
                'record': 'magnetic/D3d-1p#',
                'symbol': "D_3d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3d-D3#',
                'symbol': 'D_3d(D_3)',
                'unitary': {'N': 3, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3d-S6#',
                'symbol': 'D_3d(S_6)',
                'unitary': {'N': 3, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 3, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_6h1'",
                'order': 12,
                'record': 'magnetic/D3d-C3v#',
                'symbol': 'D_3d(C_3v)',
                'unitary': {'N': 3, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'rotation/D4d#',
                'symbol': 'D_4d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 32,
                'record': 'magnetic/D4d-1p#',
                'symbol': "D_4d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4d-D4#',
                'symbol': 'D_4d(D_4)',
                'unitary': {'N': 4, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4d-S8#',
                'symbol': 'D_4d(S_8)',
                'unitary': {'N': 4, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 4, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_8h1'",
                'order': 16,
                'record': 'magnetic/D4d-C4v#',
                'symbol': 'D_4d(C_4v)',
                'unitary': {'N': 4, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'rotation/D5d#',
                'symbol': 'D_5d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 40,
                'record': 'magnetic/D5d-1p#',
                'symbol': "D_5d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5d-D5#',
                'symbol': 'D_5d(D_5)',
                'unitary': {'N': 5, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5d-S10#',
                'symbol': 'D_5d(S_10)',
                'unitary': {'N': 5, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 5, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_10h1'",
                'order': 20,
                'record': 'magnetic/D5d-C5v#',
                'symbol': 'D_5d(C_5v)',
                'unitary': {'N': 5, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'rotation/D6d#',
                'symbol': 'D_6d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 48,
                'record': 'magnetic/D6d-1p#',
                'symbol': "D_6d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6d-D6#',
                'symbol': 'D_6d(D_6)',
                'unitary': {'N': 6, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6d-S12#',
                'symbol': 'D_6d(S_12)',
                'unitary': {'N': 6, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 6, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_12h1'",
                'order': 24,
                'record': 'magnetic/D6d-C6v#',
                'symbol': 'D_6d(C_6v)',
                'unitary': {'N': 6, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'rotation/D7d#',
                'symbol': 'D_7d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 56,
                'record': 'magnetic/D7d-1p#',
                'symbol': "D_7d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7d-D7#',
                'symbol': 'D_7d(D_7)',
                'unitary': {'N': 7, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7d-S14#',
                'symbol': 'D_7d(S_14)',
                'unitary': {'N': 7, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 7, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_14h1'",
                'order': 28,
                'record': 'magnetic/D7d-C7v#',
                'symbol': 'D_7d(C_7v)',
                'unitary': {'N': 7, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'rotation/D8d#',
                'symbol': 'D_8d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 64,
                'record': 'magnetic/D8d-1p#',
                'symbol': "D_8d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8d-D8#',
                'symbol': 'D_8d(D_8)',
                'unitary': {'N': 8, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8d-S16#',
                'symbol': 'D_8d(S_16)',
                'unitary': {'N': 8, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 8, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_16h1'",
                'order': 32,
                'record': 'magnetic/D8d-C8v#',
                'symbol': 'D_8d(C_8v)',
                'unitary': {'N': 8, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'rotation/D9d#',
                'symbol': 'D_9d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 72,
                'record': 'magnetic/D9d-1p#',
                'symbol': "D_9d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9d-D9#',
                'symbol': 'D_9d(D_9)',
                'unitary': {'N': 9, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9d-S18#',
                'symbol': 'D_9d(S_18)',
                'unitary': {'N': 9, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 9, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_18h1'",
                'order': 36,
                'record': 'magnetic/D9d-C9v#',
                'symbol': 'D_9d(C_9v)',
                'unitary': {'N': 9, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'rotation/D10d#',
                'symbol': 'D_10d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 80,
                'record': 'magnetic/D10d-1p#',
                'symbol': "D_10d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10d-D10#',
                'symbol': 'D_10d(D_10)',
                'unitary': {'N': 10, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10d-S20#',
                'symbol': 'D_10d(S_20)',
                'unitary': {'N': 10, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 10, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_20h1'",
                'order': 40,
                'record': 'magnetic/D10d-C10v#',
                'symbol': 'D_10d(C_10v)',
                'unitary': {'N': 10, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'rotation/D11d#',
                'symbol': 'D_11d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 88,
                'record': 'magnetic/D11d-1p#',
                'symbol': "D_11d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11d-D11#',
                'symbol': 'D_11d(D_11)',
                'unitary': {'N': 11, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11d-S22#',
                'symbol': 'D_11d(S_22)',
                'unitary': {'N': 11, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 11, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_22h1'",
                'order': 44,
                'record': 'magnetic/D11d-C11v#',
                'symbol': 'D_11d(C_11v)',
                'unitary': {'N': 11, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnd'},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'rotation/D12d#',
                'symbol': 'D_12d'
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnd'},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 96,
                'record': 'magnetic/D12d-1p#',
                'symbol': "D_12d1'"
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12d-D12#',
                'symbol': 'D_12d(D_12)',
                'unitary': {'N': 12, 'family': 'Dn'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12d-S24#',
                'symbol': 'D_12d(S_24)',
                'unitary': {'N': 12, 'family': 'S2n'}
            },
            {
                'centralizer': "C_2h1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'group': {'N': 12, 'family': 'Dnd'},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "D_24h1'",
                'order': 48,
                'record': 'magnetic/D12d-C12v#',
                'symbol': 'D_12d(C_12v)',
                'unitary': {'N': 12, 'family': 'Cnv'}
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 12,
                'record': 'rotation/T#',
                'symbol': 'T'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 24,
                'record': 'magnetic/T-1p#',
                'symbol': "T1'"
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 24,
                'record': 'rotation/Th#',
                'symbol': 'T_h'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 48,
                'record': 'magnetic/Th-1p#',
                'symbol': "T_h1'"
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 24,
                'record': 'magnetic/Th-T#',
                'symbol': 'T_h(T)'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 24,
                'record': 'rotation/Td#',
                'symbol': 'T_d'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 48,
                'record': 'magnetic/Td-1p#',
                'symbol': "T_d1'"
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 24,
                'record': 'magnetic/Td-T#',
                'symbol': 'T_d(T)'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 24,
                'record': 'rotation/O#',
                'symbol': 'O'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 48,
                'record': 'magnetic/O-1p#',
                'symbol': "O1'"
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 24,
                'record': 'magnetic/O-T#',
                'symbol': 'O(T)'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 48,
                'record': 'rotation/Oh#',
                'symbol': 'O_h'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 96,
                'record': 'magnetic/Oh-1p#',
                'symbol': "O_h1'"
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 48,
                'record': 'magnetic/Oh-O#',
                'symbol': 'O_h(O)'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 48,
                'record': 'magnetic/Oh-Th#',
                'symbol': 'O_h(T_h)'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "O_h1'",
                'order': 48,
                'record': 'magnetic/Oh-Td#',
                'symbol': 'O_h(T_d)'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "I_h1'",
                'order': 60,
                'record': 'rotation/I#',
                'symbol': 'I'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "I_h1'",
                'order': 120,
                'record': 'magnetic/I-1p#',
                'symbol': "I1'"
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'I',
                'normal': False,
                'normalizer': "I_h1'",
                'order': 120,
                'record': 'rotation/Ih#',
                'symbol': 'I_h'
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'II',
                'normal': False,
                'normalizer': "I_h1'",
                'order': 240,
                'record': 'magnetic/Ih-1p#',
                'symbol': "I_h1'"
            },
            {
                'centralizer': "C_i1'",
                'class_size': {'reason': 'continuous-group', 'value': None},
                'magnetic_type': 'III',
                'normal': False,
                'normalizer': "I_h1'",
                'order': 120,
                'record': 'magnetic/Ih-I#',
                'symbol': 'I_h(I)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [
                {
                    'corepresentation': 'Dg',
                    'index_range': {'from': '1', 'step': 2, 'symbol': 'K', 'to': '2J-1'},
                    'multiplicity': 1
                }
            ],
            'corepresentation': 'Dg',
            'cubes': [
                {'J': 0, 'terms': [{'corepresentation': 'Dg', 'index': 0, 'multiplicity': 1}]},
                {
                    'J': 1,
                    'terms': [
                        {'corepresentation': 'Dg', 'index': 1, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 3, 'multiplicity': 1}
                    ]
                },
                {
                    'J': 2,
                    'terms': [
                        {'corepresentation': 'Dg', 'index': 0, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 2, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 3, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 4, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 6, 'multiplicity': 1}
                    ]
                },
                {
                    'J': 3,
                    'terms': [
                        {'corepresentation': 'Dg', 'index': 1, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 3, 'multiplicity': 2},
                        {'corepresentation': 'Dg', 'index': 4, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 5, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 6, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 7, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 9, 'multiplicity': 1}
                    ]
                },
                {
                    'J': 4,
                    'terms': [
                        {'corepresentation': 'Dg', 'index': 0, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 2, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 3, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 4, 'multiplicity': 2},
                        {'corepresentation': 'Dg', 'index': 5, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 6, 'multiplicity': 2},
                        {'corepresentation': 'Dg', 'index': 7, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 8, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 9, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 10, 'multiplicity': 1},
                        {'corepresentation': 'Dg', 'index': 12, 'multiplicity': 1}
                    ]
                }
            ],
            'index': 'J',
            'symmetrized_cube': [
                {
                    'corepresentation': 'Dg',
                    'index_range': {'from': '0', 'step': 1, 'symbol': 'K', 'to': '3J'},
                    'multiplicity': 'the coefficient of t^(3J-K) in (1-t^(2J+1))(1-t^(2J+2))(1-t^(2J+3))/((1-t^2)(1-t^3))'
                }
            ],
            'symmetrized_square': [
                {
                    'corepresentation': 'Dg',
                    'index_range': {'from': '0', 'step': 2, 'symbol': 'K', 'to': '2J'},
                    'multiplicity': 1
                }
            ]
        },
        {
            'antisymmetrized_square': [
                {
                    'corepresentation': 'Dg',
                    'index_range': {'from': '1', 'step': 2, 'symbol': 'K', 'to': '2J-1'},
                    'multiplicity': 1
                }
            ],
            'corepresentation': 'Du',
            'cubes': [
                {'J': 0, 'terms': [{'corepresentation': 'Du', 'index': 0, 'multiplicity': 1}]},
                {
                    'J': 1,
                    'terms': [
                        {'corepresentation': 'Du', 'index': 1, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 3, 'multiplicity': 1}
                    ]
                },
                {
                    'J': 2,
                    'terms': [
                        {'corepresentation': 'Du', 'index': 0, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 2, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 3, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 4, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 6, 'multiplicity': 1}
                    ]
                },
                {
                    'J': 3,
                    'terms': [
                        {'corepresentation': 'Du', 'index': 1, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 3, 'multiplicity': 2},
                        {'corepresentation': 'Du', 'index': 4, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 5, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 6, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 7, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 9, 'multiplicity': 1}
                    ]
                },
                {
                    'J': 4,
                    'terms': [
                        {'corepresentation': 'Du', 'index': 0, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 2, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 3, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 4, 'multiplicity': 2},
                        {'corepresentation': 'Du', 'index': 5, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 6, 'multiplicity': 2},
                        {'corepresentation': 'Du', 'index': 7, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 8, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 9, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 10, 'multiplicity': 1},
                        {'corepresentation': 'Du', 'index': 12, 'multiplicity': 1}
                    ]
                }
            ],
            'index': 'J',
            'symmetrized_cube': [
                {
                    'corepresentation': 'Du',
                    'index_range': {'from': '0', 'step': 1, 'symbol': 'K', 'to': '3J'},
                    'multiplicity': 'the coefficient of t^(3J-K) in (1-t^(2J+1))(1-t^(2J+2))(1-t^(2J+3))/((1-t^2)(1-t^3))'
                }
            ],
            'symmetrized_square': [
                {
                    'corepresentation': 'Dg',
                    'index_range': {'from': '0', 'step': 2, 'symbol': 'K', 'to': '2J'},
                    'multiplicity': 1
                }
            ]
        }
    ],
    'unitary_irreps': 'rotation/O3#/character_functions/irrep_families',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 2, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 2, '3,1': 1},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 2, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 2, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '0',
            'level': 'Dg',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1]},
                'axial_odd': {'denominator': [2], 'numerator': [1]},
                'polar_even': {'denominator': [2], 'numerator': [1]},
                'polar_odd': {'denominator': [2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 2, '1,3': 0, '2,1': 0, '2,2': 5, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 3, '2,1': 2, '2,2': 5, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 2, '2,2': 5, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 5, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1',
            'level': 'Dg',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1]}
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
            'index': '2',
            'level': 'Dg',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]}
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
            'index': '3',
            'level': 'Dg',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]}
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
            'index': '4',
            'level': 'Dg',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1, 1, 1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 2, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 2, '3,1': 1},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 2, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 2, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '0',
            'level': 'Du',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1]},
                'axial_odd': {'denominator': [2], 'numerator': [1]},
                'polar_even': {'denominator': [2], 'numerator': [1]},
                'polar_odd': {'denominator': [2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 2, '1,3': 0, '2,1': 0, '2,2': 5, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 3, '2,1': 2, '2,2': 5, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 2, '2,2': 5, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 5, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1',
            'level': 'Du',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1]}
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
            'index': '2',
            'level': 'Du',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]}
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
            'index': '3',
            'level': 'Du',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]}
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
            'index': '4',
            'level': 'Du',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1, 1, 1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 1]}
            }
        }
    ]
}
