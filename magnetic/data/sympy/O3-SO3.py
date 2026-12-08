# O3-SO3 (O(3)(SO(3))): data/json/O3-SO3.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'class_space': 'rotation/SO3#/character_functions/class_space',
    'clebsch_gordan': {
        'J_max_tabulated': 10,
        'corepresentations': [
            'D^(0)',
            'D^(1)',
            'D^(2)',
            'D^(3)',
            'D^(4)',
            'D^(5)',
            'D^(6)',
            'D^(7)',
            'D^(8)',
            'D^(9)',
            'D^(10)'
        ],
        'group': 'O(3)(SO(3))',
        'kind': 'table',
        'products': [
            {
                'a': 'D^(0)',
                'b': 'D^(0)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0)',
                'b': 'D^(1)',
                'couplings': [
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0)',
                'b': 'D^(2)',
                'couplings': [
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0)',
                'b': 'D^(3)',
                'couplings': [
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0)',
                'b': 'D^(4)',
                'couplings': [
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0)',
                'b': 'D^(5)',
                'couplings': [
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0)',
                'b': 'D^(6)',
                'couplings': [
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0)',
                'b': 'D^(7)',
                'couplings': [
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0)',
                'b': 'D^(8)',
                'couplings': [
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0)',
                'b': 'D^(9)',
                'couplings': [
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(0)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1)',
                'b': 'D^(1)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/11/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/11/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1)',
                'b': 'D^(2)',
                'couplings': [
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/12/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/12/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1)',
                'b': 'D^(3)',
                'couplings': [
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/13/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/13/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1)',
                'b': 'D^(4)',
                'couplings': [
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/14/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/14/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1)',
                'b': 'D^(5)',
                'couplings': [
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/15/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/15/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1)',
                'b': 'D^(6)',
                'couplings': [
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/16/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/16/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1)',
                'b': 'D^(7)',
                'couplings': [
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/17/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/17/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1)',
                'b': 'D^(8)',
                'couplings': [
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/18/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/18/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1)',
                'b': 'D^(9)',
                'couplings': [
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/19/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/19/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(1)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/20/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/20/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2)',
                'b': 'D^(2)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/21/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/21/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/21/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/21/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2)',
                'b': 'D^(3)',
                'couplings': [
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/22/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/22/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/22/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/22/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2)',
                'b': 'D^(4)',
                'couplings': [
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/23/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/23/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/23/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/23/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2)',
                'b': 'D^(5)',
                'couplings': [
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/24/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/24/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/24/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/24/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2)',
                'b': 'D^(6)',
                'couplings': [
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/25/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/25/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/25/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/25/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2)',
                'b': 'D^(7)',
                'couplings': [
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/26/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/26/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/26/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/26/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2)',
                'b': 'D^(8)',
                'couplings': [
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/27/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/27/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/27/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/27/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2)',
                'b': 'D^(9)',
                'couplings': [
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/28/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/28/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/28/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/28/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(2)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/29/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/29/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/29/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/29/couplings/4',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3)',
                'b': 'D^(3)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/30/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/30/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/30/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/30/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/30/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/30/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3)',
                'b': 'D^(4)',
                'couplings': [
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/31/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/31/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/31/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/31/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/31/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/31/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3)',
                'b': 'D^(5)',
                'couplings': [
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/32/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/32/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/32/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/32/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/32/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/32/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3)',
                'b': 'D^(6)',
                'couplings': [
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/33/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/33/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/33/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/33/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/33/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/33/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3)',
                'b': 'D^(7)',
                'couplings': [
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/34/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/34/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/34/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/34/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/34/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/34/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3)',
                'b': 'D^(8)',
                'couplings': [
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/35/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/35/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/35/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/35/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/35/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/35/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3)',
                'b': 'D^(9)',
                'couplings': [
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/36/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/36/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/36/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/36/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/36/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/36/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(3)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/37/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/37/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/37/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/37/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/37/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/37/couplings/6',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4)',
                'b': 'D^(4)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/38/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/38/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/38/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/38/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/38/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/38/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/38/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/38/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4)',
                'b': 'D^(5)',
                'couplings': [
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/39/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/39/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/39/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/39/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/39/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/39/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/39/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/39/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4)',
                'b': 'D^(6)',
                'couplings': [
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/40/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/40/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/40/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/40/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/40/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/40/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/40/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/40/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4)',
                'b': 'D^(7)',
                'couplings': [
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/41/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/41/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/41/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/41/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/41/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/41/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/41/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/41/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4)',
                'b': 'D^(8)',
                'couplings': [
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/42/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/42/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/42/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/42/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/42/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/42/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/42/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/42/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4)',
                'b': 'D^(9)',
                'couplings': [
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/43/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/43/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/43/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/43/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/43/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/43/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/43/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/43/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(4)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/44/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/44/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/44/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/44/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/44/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/44/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/44/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/44/couplings/8',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5)',
                'b': 'D^(5)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/45/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5)',
                'b': 'D^(6)',
                'couplings': [
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/46/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5)',
                'b': 'D^(7)',
                'couplings': [
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/47/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5)',
                'b': 'D^(8)',
                'couplings': [
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/48/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5)',
                'b': 'D^(9)',
                'couplings': [
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/49/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(5)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/50/couplings/10',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(6)',
                'b': 'D^(6)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/51/couplings/12',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(6)',
                'b': 'D^(7)',
                'couplings': [
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/52/couplings/12',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(6)',
                'b': 'D^(8)',
                'couplings': [
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/53/couplings/12',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(6)',
                'b': 'D^(9)',
                'couplings': [
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/54/couplings/12',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(6)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/55/couplings/12',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(7)',
                'b': 'D^(7)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/56/couplings/14',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(7)',
                'b': 'D^(8)',
                'couplings': [
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/57/couplings/14',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(7)',
                'b': 'D^(9)',
                'couplings': [
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/58/couplings/14',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(7)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/59/couplings/14',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(8)',
                'b': 'D^(8)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/60/couplings/16',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(8)',
                'b': 'D^(9)',
                'couplings': [
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/61/couplings/16',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(8)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(18)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/62/couplings/16',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(9)',
                'b': 'D^(9)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/16',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/17',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(18)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/63/couplings/18',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(9)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/16',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(18)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/17',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(19)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/64/couplings/18',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'D^(10)',
                'b': 'D^(10)',
                'couplings': [
                    {
                        'c': 'D^(0)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(1)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(2)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(3)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/3',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(4)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/4',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(5)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/5',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(6)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/6',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(7)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/7',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(8)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/8',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(9)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/9',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(10)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/10',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(11)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/11',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(12)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/12',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(13)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/13',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(14)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/14',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(15)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/15',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(16)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/16',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(17)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/17',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(18)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/18',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(19)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/19',
                        'separation': 'unique'
                    },
                    {
                        'c': 'D^(20)',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/SO3#/clebsch_gordan/products/65/couplings/20',
                        'separation': 'unique'
                    }
                ]
            }
        ],
        'rules': [
            "D^(J1) (x) D^(J2) = sum_{J=|J1-J2|}^{J1+J2} D^(J), each J once; the table lists J1 <= J2 <= 10 in the order of volume I's (rotation/SO3, CONVENTIONS.md 10.6)",
            "every coupling is volume I's Condon-Shortley block C with the phase 1, by a pointer: <J1 -m1 J2 -m2 | J -M> = (-1)^(J1+J2-J) <J1 m1 J2 m2 | J M> gives (N (x) N) C = C N, N = (-1)^(J-m) in the row of m and the column of -m, the representative I Theta on the kets (CONVENTIONS.md 37.2)"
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
                }
            }
        ],
        'classes': [{'component': 'Cphi', 't0': [0, 1], 't1': [1, 2]}],
        'rows': [['D']]
    },
    'corepresentations': [
        {
            'N': {'antidiag': '(-1)^(J-m), m = J, ..., -J', 'form': 'anti-diagonal'},
            'case': 'a',
            'family': 'D',
            'index': 'J',
            'indicator': {
                'integral': [
                    {
                        'chi': {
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
                                        'coefficient': 2,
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
                        'component': 'iCphi',
                        'mass': [1, 1]
                    }
                ],
                'value': 1
            }
        }
    ],
    'domain': 'continuous',
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ]
    },
    'fusion': {
        'condition_grammar': ['always'],
        'corepresentations': ['D'],
        'index_grammar': ['J1', 'J2', 'J', '|J1-J2|', 'J1+J2', '0', '1', '2J', '2J-1'],
        'index_symbols': {'a': 'J1', 'b': 'J2', 'square': 'J'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'D', 'index': 'J1'},
                'b': {'corepresentation': 'D', 'index': 'J2'},
                'condition': 'always',
                'terms': [
                    {
                        'corepresentation': 'D',
                        'index_range': {'from': '|J1-J2|', 'step': 1, 'symbol': 'J', 'to': 'J1+J2'},
                        'multiplicity': 1
                    }
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/O3#',
        'H': 'rotation/SO3#',
        'abstract_type': 'rotation/O3#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': {'family': 'Du', 'index': 0},
                'jahn': 'aeV2',
                'properties': ['the linear magnetoelectric effect'],
                'spaces': ['polar-1', 'axial-2']
            },
            {
                'irrep': {'family': 'Du', 'index': 0},
                'jahn': 'aV3',
                'properties': ['the imaginary part of the second-order susceptibility'],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': {'family': 'Du', 'index': 0},
                'jahn': 'aV{V2}',
                'properties': ['the imaginary part of optical rectification'],
                'spaces': ['polar-1', 'axial-2']
            }
        ],
        'antiunitary_character': {'family': 'Du', 'index': 0},
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "C_i1'"
        },
        'gap_smallgroup_id': 'rotation/O3#/group/gap_smallgroup_id',
        'hermann_mauguin': "infinfm'",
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
                'record': 'rotation/SO3#'
            }
        },
        'magnetic_type': 'III',
        'normalizer': {'index': 2, 'symbol': "O(3)1'"},
        'preimage': 'magnetic-double/2O3-SO3#',
        'subgroup': 'rotation/O3#/subgroup_classes/continuous/5',
        'symbol': 'O(3)(SO(3))',
        'symmetry_number': 'rotation/O3#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/O3#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'corepresentation': 'D',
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
            }
        ],
        'every_rank': {
            'electric': '1 for J = 0',
            'electric-toroidal': '0',
            'magnetic': '1 for J = 0',
            'magnetic-toroidal': '0'
        },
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
            {'J': 4, 'kind': 'electric-toroidal', 'multiplicity': 0},
            {'J': 0, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 1, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 2, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 3, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 4, 'kind': 'magnetic-toroidal', 'multiplicity': 0},
            {'J': 0, 'kind': 'magnetic', 'multiplicity': 1},
            {'J': 1, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 2, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 3, 'kind': 'magnetic', 'multiplicity': 0},
            {'J': 4, 'kind': 'magnetic', 'multiplicity': 0}
        ],
        'rings': {
            'axial_even': 'rotation/SO3#/invariants',
            'axial_odd': 'rotation/O3#/invariants',
            'polar_even': 'rotation/O3#/invariants',
            'polar_odd': 'rotation/SO3#/invariants'
        },
        'two_vectors': {
            'counts': 'rotation/O3#/invariants/vector_pairs/0/counts',
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': 'rotation/O3#/invariants/vector_pairs/0/polynomials'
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
                'counts': 'rotation/O3#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/O3#/invariants/vector_pairs/0/polynomials'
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
                'family': 'D',
                'from': '0',
                'index': 'J',
                'kramers': False,
                'rules': {
                    'electric': [{'condition': 'K <= 2J', 'count': 1}, {'condition': 'K > 2J', 'count': 0}],
                    'electric-toroidal': [{'condition': 'always', 'count': 0}],
                    'magnetic': [{'condition': 'K <= 2J', 'count': 1}, {'condition': 'K > 2J', 'count': 0}],
                    'magnetic-toroidal': [{'condition': 'always', 'count': 0}]
                }
            }
        ],
        'file': 'data/level_couplings/O3-SO3.json.gz',
        'levels': [
            {
                'alias': 'S',
                'case': 'a',
                'dimension': 1,
                'index': '0',
                'kramers': False,
                'level': 'D',
                'operators': {'terms': [{'index': '0', 'irrep': 'Dg', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 0]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'P',
                'case': 'a',
                'dimension': 3,
                'index': '1',
                'kramers': False,
                'level': 'D',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Du', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 0, 0]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 1, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [1, 1, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'D',
                'case': 'a',
                'dimension': 5,
                'index': '2',
                'kramers': False,
                'level': 'D',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Du', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'F',
                'case': 'a',
                'dimension': 7,
                'index': '3',
                'kramers': False,
                'level': 'D',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '6', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'Du', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            },
            {
                'alias': 'G',
                'case': 'a',
                'dimension': 9,
                'index': '4',
                'kramers': False,
                'level': 'D',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '6', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '8', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'Du', 'multiplicity': 1},
                        {'index': '7', 'irrep': 'Du', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [1, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1, 1, 1, 1]},
                    'electric-toroidal': {'denominator': [], 'numerator': []},
                    'magnetic': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1, 1, 1, 1]},
                    'magnetic-toroidal': {'denominator': [], 'numerator': []}
                }
            }
        ],
        'symbols': {'index': 'J', 'rank': 'K'}
    },
    'level_operators': [
        {
            'corepresentation': 'D',
            'index': 'J',
            'terms': [
                {
                    'index_range': {'from': '0', 'step': 2, 'symbol': 'K', 'to': '2J'},
                    'irrep': 'Dg',
                    'multiplicity': 1
                },
                {
                    'index_range': {'from': '1', 'step': 2, 'symbol': 'K', 'to': '2J-1'},
                    'irrep': 'Du',
                    'multiplicity': 1
                }
            ]
        }
    ],
    'orbit_space': {
        'G': 'rotation/O3#/orbit_space',
        'H': 'rotation/SO3#/orbit_space',
        'images': {
            'axial_even': 'rotation/SO3#/orbit_space',
            'axial_odd': 'rotation/O3#/orbit_space',
            'polar_even': 'rotation/O3#/orbit_space',
            'polar_odd': 'rotation/SO3#/orbit_space'
        }
    },
    'representative': {'component': 'iCphi', 'turn': [0, 1]},
    'schema': 'point-group-atlas/magnetic/group-continuous/1',
    'signs': [{'component': 'Cphi', 'sign': 1}, {'component': 'iCphi', 'sign': -1}],
    'splitting': [
        {
            'blocks': [
                {
                    'cases': [
                        {'N': Rational(1,1), 'condition': 'J even', 'diagonal': Rational(1,1)},
                        {
                            'N': Rational(1,1),
                            'condition': 'J odd',
                            'diagonal': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'copy': 1,
                    'corepresentation': 'D',
                    'index': 'J'
                }
            ],
            'index': 'J',
            'irrep': 'Dg',
            'terms': [{'corepresentation': 'D', 'index': 'J', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'cases': [
                        {
                            'N': Rational(1,1),
                            'condition': 'J even',
                            'diagonal': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        },
                        {'N': Rational(1,1), 'condition': 'J odd', 'diagonal': Rational(1,1)}
                    ],
                    'copy': 1,
                    'corepresentation': 'D',
                    'index': 'J'
                }
            ],
            'index': 'J',
            'irrep': 'Du',
            'terms': [{'corepresentation': 'D', 'index': 'J', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 4,
            'J_min': 0,
            'block_count': 5,
            'blocks': [
                {
                    'J': 0,
                    'corepresentation': 'D',
                    'dim': 1,
                    'from': {'index': '0', 'irrep': 'Dg', 'kappa': 1},
                    'index': '0',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'D',
                    'dim': 3,
                    'from': {'index': '1', 'irrep': 'Du', 'kappa': 1},
                    'index': '1',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 3}
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'D',
                    'dim': 5,
                    'from': {'index': '2', 'irrep': 'Dg', 'kappa': 1},
                    'index': '2',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 5}
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'D',
                    'dim': 7,
                    'from': {'index': '3', 'irrep': 'Du', 'kappa': 1},
                    'index': '3',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 7}
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'D',
                    'dim': 9,
                    'from': {'index': '4', 'irrep': 'Dg', 'kappa': 1},
                    'index': '4',
                    'kappa': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 7},
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 8},
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 9}
                    ]
                }
            ],
            'vector_count': 25
        },
        'from': 'rotation/O3#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            [{'corepresentation': 'D', 'index': 0, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 1, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 2, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 3, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 4, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 5, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 6, 'multiplicity': 1}]
        ],
        'rule': 'D^(J,p) | O(3)(SO(3)) = D^(J)   [independent of p]',
        'u': [
            [{'corepresentation': 'D', 'index': 0, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 1, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 2, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 3, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 4, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 5, 'multiplicity': 1}],
            [{'corepresentation': 'D', 'index': 6, 'multiplicity': 1}]
        ]
    },
    'subduction_o3': 'rotation/SO3#/subduction_o3',
    'subgroup_classes': {
        'classes': 'rotation/O3#/subgroup_classes',
        'continuous': [
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/Cinf#',
                'symbol': 'C_inf'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/Cinfh-Cinf#',
                'symbol': 'C_infh(C_inf)'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/Cinfv-Cinf#',
                'symbol': 'C_infv(C_inf)'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/Dinf#',
                'symbol': 'D_inf'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/Dinfh-Dinf#',
                'symbol': 'D_infh(D_inf)'
            },
            {
                'centralizer': 'C_i(C_1)',
                'magnetic_type': 'I',
                'normalizer': 'O(3)(SO(3))',
                'record': 'rotation/SO3#',
                'symbol': 'SO(3)'
            }
        ],
        'edges': [
            {'lower': 'Cinf', 'upper': 'Cinfh-Cinf'},
            {'lower': 'Cinf', 'upper': 'Cinfv-Cinf'},
            {'lower': 'Cinf', 'upper': 'Dinf'},
            {'lower': 'Cinfh-Cinf', 'upper': 'Dinfh-Dinf'},
            {'lower': 'Cinfv-Cinf', 'upper': 'Dinfh-Dinf'},
            {'lower': 'Dinf', 'upper': 'Dinfh-Dinf'},
            {'lower': 'Dinf', 'upper': 'SO3'},
            {'lower': 'Dinfh-Dinf', 'upper': 'O3-SO3'},
            {'lower': 'SO3', 'upper': 'O3-SO3'}
        ],
        'finite': [
            {
                'centralizer': 'O(3)(SO(3))',
                'magnetic_type': 'I',
                'normalizer': 'O(3)(SO(3))',
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'D_infh(D_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C4#',
                'symbol': 'C_4'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C6#',
                'symbol': 'C_6'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C7#',
                'symbol': 'C_7'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C8#',
                'symbol': 'C_8'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C9#',
                'symbol': 'C_9'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C10#',
                'symbol': 'C_10'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'I',
                'normalizer': 'D_infh(D_inf)',
                'record': 'rotation/C12#',
                'symbol': 'C_12'
            },
            {
                'centralizer': 'O(3)(SO(3))',
                'magnetic_type': 'III',
                'normalizer': 'O(3)(SO(3))',
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S4-C2#',
                'symbol': 'S_4(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S6-C3#',
                'symbol': 'S_6(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S8-C4#',
                'symbol': 'S_8(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S10-C5#',
                'symbol': 'S_10(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S12-C6#',
                'symbol': 'S_12(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S14-C7#',
                'symbol': 'S_14(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S16-C8#',
                'symbol': 'S_16(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S18-C9#',
                'symbol': 'S_18(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S20-C10#',
                'symbol': 'S_20(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S22-C11#',
                'symbol': 'S_22(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/S24-C12#',
                'symbol': 'S_24(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_infh(D_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C3h-C3#',
                'symbol': 'C_3h(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C4h-C4#',
                'symbol': 'C_4h(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C5h-C5#',
                'symbol': 'C_5h(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C6h-C6#',
                'symbol': 'C_6h(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C7h-C7#',
                'symbol': 'C_7h(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C8h-C8#',
                'symbol': 'C_8h(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C9h-C9#',
                'symbol': 'C_9h(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C10h-C10#',
                'symbol': 'C_10h(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C11h-C11#',
                'symbol': 'C_11h(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_infh(C_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C12h-C12#',
                'symbol': 'C_12h(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_infh(D_inf)',
                'magnetic_type': 'III',
                'normalizer': 'D_infh(D_inf)',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'N': 1, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_2h(D_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_4h(D_4)',
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'N': 2, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_6h(D_6)',
                'record': 'magnetic/C3v-C3#',
                'symbol': 'C_3v(C_3)',
                'unitary': {'N': 3, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_8h(D_8)',
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'N': 4, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_10h(D_10)',
                'record': 'magnetic/C5v-C5#',
                'symbol': 'C_5v(C_5)',
                'unitary': {'N': 5, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_12h(D_12)',
                'record': 'magnetic/C6v-C6#',
                'symbol': 'C_6v(C_6)',
                'unitary': {'N': 6, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_14h(D_14)',
                'record': 'magnetic/C7v-C7#',
                'symbol': 'C_7v(C_7)',
                'unitary': {'N': 7, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_16h(D_16)',
                'record': 'magnetic/C8v-C8#',
                'symbol': 'C_8v(C_8)',
                'unitary': {'N': 8, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_18h(D_18)',
                'record': 'magnetic/C9v-C9#',
                'symbol': 'C_9v(C_9)',
                'unitary': {'N': 9, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_20h(D_20)',
                'record': 'magnetic/C10v-C10#',
                'symbol': 'C_10v(C_10)',
                'unitary': {'N': 10, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_22h(D_22)',
                'record': 'magnetic/C11v-C11#',
                'symbol': 'C_11v(C_11)',
                'unitary': {'N': 11, 'family': 'Cn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_24h(D_24)',
                'record': 'magnetic/C12v-C12#',
                'symbol': 'C_12v(C_12)',
                'unitary': {'N': 12, 'family': 'Cn'}
            },
            {
                'centralizer': 'D_2h(D_2)',
                'magnetic_type': 'I',
                'normalizer': 'O_h(O)',
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_6h(D_6)',
                'record': 'rotation/D3#',
                'symbol': 'D_3'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_8h(D_8)',
                'record': 'rotation/D4#',
                'symbol': 'D_4'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_10h(D_10)',
                'record': 'rotation/D5#',
                'symbol': 'D_5'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_12h(D_12)',
                'record': 'rotation/D6#',
                'symbol': 'D_6'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_14h(D_14)',
                'record': 'rotation/D7#',
                'symbol': 'D_7'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_16h(D_16)',
                'record': 'rotation/D8#',
                'symbol': 'D_8'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_18h(D_18)',
                'record': 'rotation/D9#',
                'symbol': 'D_9'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_20h(D_20)',
                'record': 'rotation/D10#',
                'symbol': 'D_10'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_22h(D_22)',
                'record': 'rotation/D11#',
                'symbol': 'D_11'
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'I',
                'normalizer': 'D_24h(D_24)',
                'record': 'rotation/D12#',
                'symbol': 'D_12'
            },
            {
                'centralizer': 'D_2h(D_2)',
                'magnetic_type': 'III',
                'normalizer': 'O_h(O)',
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'N': 2, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_6h(D_6)',
                'record': 'magnetic/D3h-D3#',
                'symbol': 'D_3h(D_3)',
                'unitary': {'N': 3, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_8h(D_8)',
                'record': 'magnetic/D4h-D4#',
                'symbol': 'D_4h(D_4)',
                'unitary': {'N': 4, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_10h(D_10)',
                'record': 'magnetic/D5h-D5#',
                'symbol': 'D_5h(D_5)',
                'unitary': {'N': 5, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_12h(D_12)',
                'record': 'magnetic/D6h-D6#',
                'symbol': 'D_6h(D_6)',
                'unitary': {'N': 6, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_14h(D_14)',
                'record': 'magnetic/D7h-D7#',
                'symbol': 'D_7h(D_7)',
                'unitary': {'N': 7, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_16h(D_16)',
                'record': 'magnetic/D8h-D8#',
                'symbol': 'D_8h(D_8)',
                'unitary': {'N': 8, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_18h(D_18)',
                'record': 'magnetic/D9h-D9#',
                'symbol': 'D_9h(D_9)',
                'unitary': {'N': 9, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_20h(D_20)',
                'record': 'magnetic/D10h-D10#',
                'symbol': 'D_10h(D_10)',
                'unitary': {'N': 10, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_22h(D_22)',
                'record': 'magnetic/D11h-D11#',
                'symbol': 'D_11h(D_11)',
                'unitary': {'N': 11, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_24h(D_24)',
                'record': 'magnetic/D12h-D12#',
                'symbol': 'D_12h(D_12)',
                'unitary': {'N': 12, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_4h(D_4)',
                'record': 'magnetic/D2d-D2#',
                'symbol': 'D_2d(D_2)',
                'unitary': {'N': 2, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_6h(D_6)',
                'record': 'magnetic/D3d-D3#',
                'symbol': 'D_3d(D_3)',
                'unitary': {'N': 3, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_8h(D_8)',
                'record': 'magnetic/D4d-D4#',
                'symbol': 'D_4d(D_4)',
                'unitary': {'N': 4, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_10h(D_10)',
                'record': 'magnetic/D5d-D5#',
                'symbol': 'D_5d(D_5)',
                'unitary': {'N': 5, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_12h(D_12)',
                'record': 'magnetic/D6d-D6#',
                'symbol': 'D_6d(D_6)',
                'unitary': {'N': 6, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_14h(D_14)',
                'record': 'magnetic/D7d-D7#',
                'symbol': 'D_7d(D_7)',
                'unitary': {'N': 7, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_16h(D_16)',
                'record': 'magnetic/D8d-D8#',
                'symbol': 'D_8d(D_8)',
                'unitary': {'N': 8, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_18h(D_18)',
                'record': 'magnetic/D9d-D9#',
                'symbol': 'D_9d(D_9)',
                'unitary': {'N': 9, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_20h(D_20)',
                'record': 'magnetic/D10d-D10#',
                'symbol': 'D_10d(D_10)',
                'unitary': {'N': 10, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_22h(D_22)',
                'record': 'magnetic/D11d-D11#',
                'symbol': 'D_11d(D_11)',
                'unitary': {'N': 11, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_2h(C_2)',
                'magnetic_type': 'III',
                'normalizer': 'D_24h(D_24)',
                'record': 'magnetic/D12d-D12#',
                'symbol': 'D_12d(D_12)',
                'unitary': {'N': 12, 'family': 'Dn'}
            },
            {
                'centralizer': 'C_i(C_1)',
                'magnetic_type': 'I',
                'normalizer': 'O_h(O)',
                'record': 'rotation/T#',
                'symbol': 'T'
            },
            {
                'centralizer': 'C_i(C_1)',
                'magnetic_type': 'III',
                'normalizer': 'O_h(O)',
                'record': 'magnetic/Th-T#',
                'symbol': 'T_h(T)'
            },
            {
                'centralizer': 'C_i(C_1)',
                'magnetic_type': 'III',
                'normalizer': 'O_h(O)',
                'record': 'magnetic/Td-T#',
                'symbol': 'T_d(T)'
            },
            {
                'centralizer': 'C_i(C_1)',
                'magnetic_type': 'I',
                'normalizer': 'O_h(O)',
                'record': 'rotation/O#',
                'symbol': 'O'
            },
            {
                'centralizer': 'C_i(C_1)',
                'magnetic_type': 'III',
                'normalizer': 'O_h(O)',
                'record': 'magnetic/Oh-O#',
                'symbol': 'O_h(O)'
            },
            {
                'centralizer': 'C_i(C_1)',
                'magnetic_type': 'I',
                'normalizer': 'I_h(I)',
                'record': 'rotation/I#',
                'symbol': 'I'
            },
            {
                'centralizer': 'C_i(C_1)',
                'magnetic_type': 'III',
                'normalizer': 'I_h(I)',
                'record': 'magnetic/Ih-I#',
                'symbol': 'I_h(I)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [
                {
                    'corepresentation': 'D',
                    'index_range': {'from': '1', 'step': 2, 'symbol': 'K', 'to': '2J-1'},
                    'multiplicity': 1
                }
            ],
            'corepresentation': 'D',
            'cubes': [
                {'J': 0, 'terms': [{'corepresentation': 'D', 'index': 0, 'multiplicity': 1}]},
                {
                    'J': 1,
                    'terms': [
                        {'corepresentation': 'D', 'index': 1, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 3, 'multiplicity': 1}
                    ]
                },
                {
                    'J': 2,
                    'terms': [
                        {'corepresentation': 'D', 'index': 0, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 2, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 3, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 4, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 6, 'multiplicity': 1}
                    ]
                },
                {
                    'J': 3,
                    'terms': [
                        {'corepresentation': 'D', 'index': 1, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 3, 'multiplicity': 2},
                        {'corepresentation': 'D', 'index': 4, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 5, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 6, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 7, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 9, 'multiplicity': 1}
                    ]
                },
                {
                    'J': 4,
                    'terms': [
                        {'corepresentation': 'D', 'index': 0, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 2, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 3, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 4, 'multiplicity': 2},
                        {'corepresentation': 'D', 'index': 5, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 6, 'multiplicity': 2},
                        {'corepresentation': 'D', 'index': 7, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 8, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 9, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 10, 'multiplicity': 1},
                        {'corepresentation': 'D', 'index': 12, 'multiplicity': 1}
                    ]
                }
            ],
            'index': 'J',
            'symmetrized_cube': [
                {
                    'corepresentation': 'D',
                    'index_range': {'from': '0', 'step': 1, 'symbol': 'K', 'to': '3J'},
                    'multiplicity': 'the coefficient of t^(3J-K) in (1-t^(2J+1))(1-t^(2J+2))(1-t^(2J+3))/((1-t^2)(1-t^3))'
                }
            ],
            'symmetrized_square': [
                {
                    'corepresentation': 'D',
                    'index_range': {'from': '0', 'step': 2, 'symbol': 'K', 'to': '2J'},
                    'multiplicity': 1
                }
            ]
        }
    ],
    'unitary_irreps': 'rotation/SO3#/character_functions/irrep_families',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 1, '2,1': 0, '2,2': 2, '3,1': 1},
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
            'level': 'D',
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
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 3, '2,1': 2, '2,2': 5, '3,1': 3},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 3, '2,1': 2, '2,2': 5, '3,1': 3},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 1, '2,1': 2, '2,2': 5, '3,1': 1},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 1, '2,1': 1, '2,2': 5, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '1',
            'level': 'D',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 1, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '2',
            'level': 'D',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '3',
            'level': 'D',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1, 1, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 3, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'index': '4',
            'level': 'D',
            'series': {
                'axial_even': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 1]},
                'axial_odd': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1, 1, 1, 1, 1]},
                'polar_even': {'denominator': [2], 'numerator': [1, 1, 1, 1, 1, 1, 1, 1, 1]},
                'polar_odd': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 1]}
            }
        }
    ]
}
