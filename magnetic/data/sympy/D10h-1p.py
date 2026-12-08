# D10h-1p (D_10h1'): data/json/D10h-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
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
            'E4u'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'A1g',
                'b': 'A1g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'A2g',
                'couplings': [
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'B1g',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'B2g',
                'couplings': [
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E2g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'A2g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'B1g',
                'couplings': [
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'B2g',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E2g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'B1g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'B2g',
                'couplings': [
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E2g',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'B2g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E2g',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/58/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E2g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/59/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/60/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/61/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/61/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/66/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/66/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/67/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/68/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/69/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/69/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E2g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/70/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/70/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/71/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/71/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/72/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/77/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/78/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/78/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/79/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/79/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/80/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/81/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/81/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/82/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/87/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/88/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/88/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/89/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/89/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/90/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/91/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/91/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/96/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/96/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/97/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/98/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/99/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/99/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/107/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/126/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/126/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/126/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/127/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/127/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/128/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/128/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/129/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/129/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/129/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/130/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/130/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/131/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/131/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/131/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/132/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/132/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/133/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/133/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/134/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/134/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/135/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/135/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D10h#/clebsch_gordan/products/135/couplings/2',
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
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1)
            ]
        ],
        'classes': [
            ['E'],
            ['C10'],
            ['C5'],
            ['C103'],
            ['C52'],
            ['C2'],
            ['C2p'],
            ['C2pp'],
            ['i'],
            ['sh'],
            ['S10'],
            ['S5'],
            ['S103'],
            ['S53'],
            ['sv'],
            ['sd']
        ],
        'rows': [
            ['A1g'],
            ['A2g'],
            ['B1g'],
            ['B2g'],
            ['E1g'],
            ['E2g'],
            ['E3g'],
            ['E4g'],
            ['A1u'],
            ['A2u'],
            ['B1u'],
            ['B2u'],
            ['E1u'],
            ['E2u'],
            ['E3u'],
            ['E4u']
        ]
    },
    'corepresentations': [
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/0/couplings/0',
            'case': 'a',
            'irrep': 'A1g'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/16/couplings/0',
            'case': 'a',
            'irrep': 'A2g'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/31/couplings/0',
            'case': 'a',
            'irrep': 'B1g'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/45/couplings/0',
            'case': 'a',
            'irrep': 'B2g'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/58/couplings/0',
            'case': 'a',
            'irrep': 'E1g'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/70/couplings/0',
            'case': 'a',
            'irrep': 'E2g'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/81/couplings/0',
            'case': 'a',
            'irrep': 'E3g'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/91/couplings/0',
            'case': 'a',
            'irrep': 'E4g'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/100/couplings/0',
            'case': 'a',
            'irrep': 'A1u'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/108/couplings/0',
            'case': 'a',
            'irrep': 'A2u'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/115/couplings/0',
            'case': 'a',
            'irrep': 'B1u'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/121/couplings/0',
            'case': 'a',
            'irrep': 'B2u'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/126/couplings/0',
            'case': 'a',
            'irrep': 'E1u'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/130/couplings/0',
            'case': 'a',
            'irrep': 'E2u'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/133/couplings/0',
            'case': 'a',
            'irrep': 'E3u'
        },
        {
            'N': 'rotation/D10h#/clebsch_gordan/products/135/couplings/0',
            'case': 'a',
            'irrep': 'E4u'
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
            'E4u'
        ],
        'products': [
            {'a': 'A1g', 'b': 'A1g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2g', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B1g', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B2g', 'terms': [{'corepresentation': 'B2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E2g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E3g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E4g', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A1u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B1u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B2u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E3u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E4u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B1g', 'terms': [{'corepresentation': 'B2g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B2g', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E2g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E3g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E4g', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A1u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B1u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B2u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E3u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E4u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B1g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B2g', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E1g', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E2g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E3g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E4g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'A1u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'A2u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B1u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B2u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E1u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E2u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E3u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E4u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'B2g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E1g', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E2g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E3g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E4g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'A1u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'A2u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'B1u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'B2u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E1u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E2u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E3u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E4u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {
                'a': 'E1g',
                'b': 'E1g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E2g',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E3g',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E4g',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {'a': 'E1g', 'b': 'A1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'A2u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'B1u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'B2u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {
                'a': 'E1g',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E2g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3g',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E4g',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {'a': 'E2g', 'b': 'A1u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'E2g', 'b': 'A2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'E2g', 'b': 'B1u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'E2g', 'b': 'B2u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {
                'a': 'E2g',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E1u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E4g',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {'a': 'E3g', 'b': 'A1u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'E3g', 'b': 'A2u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'E3g', 'b': 'B1u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'E3g', 'b': 'B2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {
                'a': 'E3g',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E1u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E4g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {'a': 'E4g', 'b': 'A1u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'E4g', 'b': 'A2u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'E4g', 'b': 'B1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E4g', 'b': 'B2u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {
                'a': 'E4g',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {'a': 'A1u', 'b': 'A1u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'A2u', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'B1u', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'B2u', 'terms': [{'corepresentation': 'B2g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'E2u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'E3u', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'E4u', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'A2u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'B1u', 'terms': [{'corepresentation': 'B2g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'B2u', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E2u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E3u', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E4u', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'B1u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'B2u', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E1u', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E2u', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E3u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E4u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'B2u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E1u', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E2u', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E3u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E4u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {
                'a': 'E1u',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/D10h#',
        'abstract_type': 'Z_2 x Z_2 x Z_2 x Dih(10)',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'D_10h x Z_2^T'}],
        'centralizer': {'normalizer_index': 20, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': [80, 51],
        'hermann_mauguin': "10/mmm1'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D10#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D10h#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D10h#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D10h#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "D_20h1'"},
        'preimage': 'magnetic-double/2D10h-1p#',
        'symbol': "D_10h1'",
        'symmetry_number': 'rotation/D10h#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D10h#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A1g',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A2g',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'B1g',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'B2g',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E1g',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '10,0'},
                            {'e': Rational(1,1), 'exponents': '0,10'}
                        ],
                        'degree': 10
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10h#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10h#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E2g',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '5,0'},
                            {'e': Rational(1,1), 'exponents': '0,5'}
                        ],
                        'degree': 5
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10h#/subduction_unitary/levels/1/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10h#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E3g',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '10,0'},
                            {'e': Rational(1,1), 'exponents': '0,10'}
                        ],
                        'degree': 10
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10h#/subduction_unitary/levels/2/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10h#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E4g',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '5,0'},
                            {'e': Rational(1,1), 'exponents': '0,5'}
                        ],
                        'degree': 5
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10h#/subduction_unitary/levels/3/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10h#/subduction_unitary/levels/3/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A1u',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A2u',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'B1u',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'B2u',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E1u',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '10,0'},
                            {'e': Rational(1,1), 'exponents': '0,10'}
                        ],
                        'degree': 10
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10h#/subduction_unitary/levels/4/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10h#/subduction_unitary/levels/4/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E2u',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '10,0'},
                            {'e': Rational(1,1), 'exponents': '0,10'}
                        ],
                        'degree': 10
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10h#/subduction_unitary/levels/5/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10h#/subduction_unitary/levels/5/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E3u',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '10,0'},
                            {'e': Rational(1,1), 'exponents': '0,10'}
                        ],
                        'degree': 10
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10h#/subduction_unitary/levels/6/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10h#/subduction_unitary/levels/6/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E4u',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '10,0'},
                            {'e': Rational(1,1), 'exponents': '0,10'}
                        ],
                        'degree': 10
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D10h#/subduction_unitary/levels/7/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D10h#/subduction_unitary/levels/7/symmetric/generating_function/numerators/0/coefficients'
                }
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D10h#/subduction_o3/parities/g/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D10h#/subduction_o3/parities/u/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D10h#/subduction_o3/parities/g/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D10h#/subduction_o3/parities/u/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D10h#/subduction_o3/parities/g/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D10h#/subduction_o3/parities/u/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D10h#/subduction_o3/parities/g/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D10h#/subduction_o3/parities/u/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D10h#/subduction_o3/parities/g/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D10h#/subduction_o3/parities/u/table/4/A1g'
            }
        ],
        'rings': {
            'axial_even': 'rotation/D10#/invariants',
            'axial_odd': 'rotation/D10h#/invariants',
            'polar_even': 'rotation/D10h#/invariants',
            'polar_odd': 'rotation/D10h#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 0},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 0},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 0},
                {'a': 2, 'b': 2, 'count': 6},
                {'a': 2, 'b': 3, 'count': 0},
                {'a': 2, 'b': 4, 'count': 10},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 0},
                {'a': 4, 'b': 2, 'count': 10},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {'a': 1, 'b': 3, 'basis': []},
                {'a': 2, 'b': 1, 'basis': []},
                'rotation/D10h#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D10h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D10h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D10h#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D10h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D10h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D10h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D10h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D10h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D10h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D10h#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D10h#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D10h#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [{'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)}]
                    },
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D10h#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D10h#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/D10h#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D10h-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1g',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2g',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'B1g',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'B2g',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1g',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'E2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E2g',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'E4g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 4, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E3g',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'E4g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 4, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E4g',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'E2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1u',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2u',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'B1u',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'B2u',
                'operators': {'even': [{'corepresentation': 'A1g', 'multiplicity': 1}], 'odd': []},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 0, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1u',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'E2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E2u',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'E4g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 4, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E3u',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'E4g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 4, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E4u',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'E2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 2},
                        {'corepresentation': 'E1g', 'multiplicity': 1},
                        {'corepresentation': 'E2g', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 1},
                        {'corepresentation': 'E1g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 3,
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
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 3},
                        {'corepresentation': 'E1g', 'multiplicity': 2},
                        {'corepresentation': 'E2g', 'multiplicity': 2},
                        {'corepresentation': 'E3g', 'multiplicity': 1},
                        {'corepresentation': 'E4g', 'multiplicity': 1}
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
                    'electric': {'count': [3, 0, 7, 0, 9]},
                    'electric-toroidal': {'count': [0, 2, 0, 5, 0]},
                    'magnetic': {'count': [0, 4, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [3, 0, 4, 0, 2, 0, 1, 0, 3, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 2, 0, 3, 0, 1, 0, 2, 0, 4, 0, 3]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 4, 0, 2, 0, 0, 0, 1, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 3, 0, 1, 0, 0, 0, 2, 0, 4]}
                }
            }
        ]
    },
    'permutation_representations': 'rotation/D10h#/permutation_representations',
    'schema': 'point-group-atlas/magnetic/group/1',
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {
                'A1g': 1,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'B1g': 0,
                'B1u': 0,
                'B2g': 0,
                'B2u': 0,
                'E1g': 0,
                'E1u': 0,
                'E2g': 0,
                'E2u': 0,
                'E3g': 0,
                'E3u': 0,
                'E4g': 0,
                'E4u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 1,
                'A2u': 0,
                'B1g': 0,
                'B1u': 0,
                'B2g': 0,
                'B2u': 0,
                'E1g': 1,
                'E1u': 0,
                'E2g': 0,
                'E2u': 0,
                'E3g': 0,
                'E3u': 0,
                'E4g': 0,
                'E4u': 0
            },
            {
                'A1g': 1,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'B1g': 0,
                'B1u': 0,
                'B2g': 0,
                'B2u': 0,
                'E1g': 1,
                'E1u': 0,
                'E2g': 1,
                'E2u': 0,
                'E3g': 0,
                'E3u': 0,
                'E4g': 0,
                'E4u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 1,
                'A2u': 0,
                'B1g': 0,
                'B1u': 0,
                'B2g': 0,
                'B2u': 0,
                'E1g': 1,
                'E1u': 0,
                'E2g': 1,
                'E2u': 0,
                'E3g': 1,
                'E3u': 0,
                'E4g': 0,
                'E4u': 0
            },
            {
                'A1g': 1,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'B1g': 0,
                'B1u': 0,
                'B2g': 0,
                'B2u': 0,
                'E1g': 1,
                'E1u': 0,
                'E2g': 1,
                'E2u': 0,
                'E3g': 1,
                'E3u': 0,
                'E4g': 1,
                'E4u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 1,
                'A2u': 0,
                'B1g': 1,
                'B1u': 0,
                'B2g': 1,
                'B2u': 0,
                'E1g': 1,
                'E1u': 0,
                'E2g': 1,
                'E2u': 0,
                'E3g': 1,
                'E3u': 0,
                'E4g': 1,
                'E4u': 0
            },
            {
                'A1g': 1,
                'A1u': 0,
                'A2g': 0,
                'A2u': 0,
                'B1g': 1,
                'B1u': 0,
                'B2g': 1,
                'B2u': 0,
                'E1g': 1,
                'E1u': 0,
                'E2g': 1,
                'E2u': 0,
                'E3g': 1,
                'E3u': 0,
                'E4g': 2,
                'E4u': 0
            }
        ],
        'u': [
            {
                'A1g': 0,
                'A1u': 1,
                'A2g': 0,
                'A2u': 0,
                'B1g': 0,
                'B1u': 0,
                'B2g': 0,
                'B2u': 0,
                'E1g': 0,
                'E1u': 0,
                'E2g': 0,
                'E2u': 0,
                'E3g': 0,
                'E3u': 0,
                'E4g': 0,
                'E4u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 0,
                'A2u': 1,
                'B1g': 0,
                'B1u': 0,
                'B2g': 0,
                'B2u': 0,
                'E1g': 0,
                'E1u': 1,
                'E2g': 0,
                'E2u': 0,
                'E3g': 0,
                'E3u': 0,
                'E4g': 0,
                'E4u': 0
            },
            {
                'A1g': 0,
                'A1u': 1,
                'A2g': 0,
                'A2u': 0,
                'B1g': 0,
                'B1u': 0,
                'B2g': 0,
                'B2u': 0,
                'E1g': 0,
                'E1u': 1,
                'E2g': 0,
                'E2u': 1,
                'E3g': 0,
                'E3u': 0,
                'E4g': 0,
                'E4u': 0
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 0,
                'A2u': 1,
                'B1g': 0,
                'B1u': 0,
                'B2g': 0,
                'B2u': 0,
                'E1g': 0,
                'E1u': 1,
                'E2g': 0,
                'E2u': 1,
                'E3g': 0,
                'E3u': 1,
                'E4g': 0,
                'E4u': 0
            },
            {
                'A1g': 0,
                'A1u': 1,
                'A2g': 0,
                'A2u': 0,
                'B1g': 0,
                'B1u': 0,
                'B2g': 0,
                'B2u': 0,
                'E1g': 0,
                'E1u': 1,
                'E2g': 0,
                'E2u': 1,
                'E3g': 0,
                'E3u': 1,
                'E4g': 0,
                'E4u': 1
            },
            {
                'A1g': 0,
                'A1u': 0,
                'A2g': 0,
                'A2u': 1,
                'B1g': 0,
                'B1u': 1,
                'B2g': 0,
                'B2u': 1,
                'E1g': 0,
                'E1u': 1,
                'E2g': 0,
                'E2u': 1,
                'E3g': 0,
                'E3u': 1,
                'E4g': 0,
                'E4u': 1
            },
            {
                'A1g': 0,
                'A1u': 1,
                'A2g': 0,
                'A2u': 0,
                'B1g': 0,
                'B1u': 1,
                'B2g': 0,
                'B2u': 1,
                'E1g': 0,
                'E1u': 1,
                'E2g': 0,
                'E2u': 1,
                'E3g': 0,
                'E3u': 1,
                'E4g': 0,
                'E4u': 2
            }
        ]
    },
    'subduction_o3': 'rotation/D10h#/subduction_o3',
    'subgroup_lattice': {
        'nodes': [
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n133',
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n133',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n02',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n82',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n03',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n82',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n133',
                'order': 2,
                'record': 'rotation/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n133',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n06',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n82',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n07',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n82',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n08',
                'magnetic_type': 'II',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n133',
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n09',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n133',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n10',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n82',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n11',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n82',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n12',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n133',
                'order': 2,
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n13',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n133',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n14',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n82',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n15',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n82',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n16',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n17',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n133',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n01', 'n06', 'n07'],
                'id': 'n18',
                'magnetic_type': 'I',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n02', 'n04', 'n07'],
                'id': 'n19',
                'magnetic_type': 'I',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n02', 'n05', 'n06'],
                'id': 'n20',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n03', 'n04', 'n06'],
                'id': 'n21',
                'magnetic_type': 'I',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n03', 'n05', 'n07'],
                'id': 'n22',
                'magnetic_type': 'I',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n01', 'n08', 'n09'],
                'id': 'n23',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n133',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n02', 'n08', 'n10'],
                'id': 'n24',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n03', 'n08', 'n11'],
                'id': 'n25',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n04', 'n08', 'n12'],
                'id': 'n26',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n133',
                'order': 4,
                'record': 'magnetic/S2-1p#',
                'symbol': "S_21'"
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n05', 'n08', 'n13'],
                'id': 'n27',
                'magnetic_type': 'II',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n133',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n06', 'n08', 'n14'],
                'id': 'n28',
                'magnetic_type': 'II',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n07', 'n08', 'n15'],
                'id': 'n29',
                'magnetic_type': 'II',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n01', 'n10', 'n11'],
                'id': 'n30',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n02', 'n09', 'n11'],
                'id': 'n31',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n03', 'n09', 'n10'],
                'id': 'n32',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 2, 'node': 'n03'}
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n01', 'n12', 'n13'],
                'id': 'n33',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n133',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n04', 'n09', 'n13'],
                'id': 'n34',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n133',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n05', 'n09', 'n12'],
                'id': 'n35',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n133',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n01', 'n14', 'n15'],
                'id': 'n36',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n06', 'n09', 'n15'],
                'id': 'n37',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n07', 'n09', 'n14'],
                'id': 'n38',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 2, 'node': 'n07'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n02', 'n12', 'n15'],
                'id': 'n39',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n04', 'n10', 'n15'],
                'id': 'n40',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n07', 'n10', 'n12'],
                'id': 'n41',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 2, 'node': 'n07'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n02', 'n13', 'n14'],
                'id': 'n42',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n05', 'n10', 'n14'],
                'id': 'n43',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n06', 'n10', 'n13'],
                'id': 'n44',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n03', 'n12', 'n14'],
                'id': 'n45',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n04', 'n11', 'n14'],
                'id': 'n46',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n06', 'n11', 'n12'],
                'id': 'n47',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 3, 'node': 'n06'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n03', 'n13', 'n15'],
                'id': 'n48',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n05', 'n11', 'n15'],
                'id': 'n49',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n07', 'n11', 'n13'],
                'id': 'n50',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n82',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n51',
                'magnetic_type': 'I',
                'node': 'n15',
                'normal': True,
                'normalizer': 'n133',
                'order': 5,
                'record': 'rotation/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n16', 'n17', 'n18', 'n19', 'n20', 'n21', 'n22'],
                'id': 'n52',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'rotation/D2h#',
                'symbol': 'D_2h'
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n16', 'n23', 'n24', 'n25', 'n30', 'n31', 'n32'],
                'id': 'n53',
                'magnetic_type': 'II',
                'node': 'n08',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/D2-1p#',
                'symbol': "D_21'"
            },
            {
                'centralizer': 'n133',
                'class_size': 1,
                'covers': ['n17', 'n23', 'n26', 'n27', 'n33', 'n34', 'n35'],
                'id': 'n54',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n133',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n18', 'n23', 'n28', 'n29', 'n36', 'n37', 'n38'],
                'id': 'n55',
                'magnetic_type': 'II',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n19', 'n24', 'n26', 'n29', 'n39', 'n40', 'n41'],
                'id': 'n56',
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n20', 'n24', 'n27', 'n28', 'n42', 'n43', 'n44'],
                'id': 'n57',
                'magnetic_type': 'II',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n21', 'n25', 'n26', 'n28', 'n45', 'n46', 'n47'],
                'id': 'n58',
                'magnetic_type': 'II',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n22', 'n25', 'n27', 'n29', 'n48', 'n49', 'n50'],
                'id': 'n59',
                'magnetic_type': 'II',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n16', 'n33', 'n36', 'n39', 'n42', 'n45', 'n48'],
                'id': 'n60',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n17', 'n30', 'n36', 'n40', 'n43', 'n46', 'n49'],
                'id': 'n61',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n18', 'n30', 'n33', 'n41', 'n44', 'n47', 'n50'],
                'id': 'n62',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n19', 'n31', 'n34', 'n38', 'n42', 'n46', 'n50'],
                'id': 'n63',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n20', 'n31', 'n35', 'n37', 'n39', 'n47', 'n49'],
                'id': 'n64',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n21', 'n32', 'n34', 'n37', 'n40', 'n44', 'n48'],
                'id': 'n65',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 2, 'node': 'n13'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n22', 'n32', 'n35', 'n38', 'n41', 'n43', 'n45'],
                'id': 'n66',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n82',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 2, 'node': 'n14'}
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n01', 'n51'],
                'id': 'n67',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'rotation/C10#',
                'symbol': 'C_10'
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n02', 'n51'],
                'id': 'n68',
                'magnetic_type': 'I',
                'node': 'n18',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'rotation/D5#',
                'symbol': 'D_5'
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n03', 'n51'],
                'id': 'n69',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'rotation/D5#',
                'symbol': 'D_5'
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n04', 'n51'],
                'id': 'n70',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'rotation/S10#',
                'symbol': 'S_10'
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n05', 'n51'],
                'id': 'n71',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'rotation/C5h#',
                'symbol': 'C_5h'
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n06', 'n51'],
                'id': 'n72',
                'magnetic_type': 'I',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'rotation/C5v#',
                'symbol': 'C_5v'
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n07', 'n51'],
                'id': 'n73',
                'magnetic_type': 'I',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'rotation/C5v#',
                'symbol': 'C_5v'
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n08', 'n51'],
                'id': 'n74',
                'magnetic_type': 'II',
                'node': 'n15',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'magnetic/C5-1p#',
                'symbol': "C_51'"
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n09', 'n51'],
                'id': 'n75',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'magnetic/C10-C5#',
                'symbol': 'C_10(C_5)',
                'unitary': {'member': 0, 'node': 'n15'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n10', 'n51'],
                'id': 'n76',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'magnetic/D5-C5#',
                'symbol': 'D_5(C_5)',
                'unitary': {'member': 0, 'node': 'n15'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n11', 'n51'],
                'id': 'n77',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'magnetic/D5-C5#',
                'symbol': 'D_5(C_5)',
                'unitary': {'member': 0, 'node': 'n15'}
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n12', 'n51'],
                'id': 'n78',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'magnetic/S10-C5#',
                'symbol': 'S_10(C_5)',
                'unitary': {'member': 0, 'node': 'n15'}
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n13', 'n51'],
                'id': 'n79',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'magnetic/C5h-C5#',
                'symbol': 'C_5h(C_5)',
                'unitary': {'member': 0, 'node': 'n15'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n14', 'n51'],
                'id': 'n80',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'magnetic/C5v-C5#',
                'symbol': 'C_5v(C_5)',
                'unitary': {'member': 0, 'node': 'n15'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n15', 'n51'],
                'id': 'n81',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n133',
                'order': 10,
                'record': 'magnetic/C5v-C5#',
                'symbol': 'C_5v(C_5)',
                'unitary': {'member': 0, 'node': 'n15'}
            },
            {
                'centralizer': 'n82',
                'class_size': 5,
                'covers': ['n52', 'n53', 'n54', 'n55', 'n56', 'n57', 'n58', 'n59', 'n60', 'n61', 'n62', 'n63', 'n64', 'n65', 'n66'],
                'id': 'n82',
                'magnetic_type': 'II',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n82',
                'order': 16,
                'record': 'magnetic/D2h-1p#',
                'symbol': "D_2h1'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n16', 'n67', 'n68', 'n69'],
                'id': 'n83',
                'magnetic_type': 'I',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'rotation/D10#',
                'symbol': 'D_10'
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n17', 'n67', 'n70', 'n71'],
                'id': 'n84',
                'magnetic_type': 'I',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'rotation/C10h#',
                'symbol': 'C_10h'
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n18', 'n67', 'n72', 'n73'],
                'id': 'n85',
                'magnetic_type': 'I',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'rotation/C10v#',
                'symbol': 'C_10v'
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n19', 'n68', 'n70', 'n73'],
                'id': 'n86',
                'magnetic_type': 'I',
                'node': 'n27',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'rotation/D5d#',
                'symbol': 'D_5d'
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n20', 'n68', 'n71', 'n72'],
                'id': 'n87',
                'magnetic_type': 'I',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'rotation/D5h#',
                'symbol': 'D_5h'
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n21', 'n69', 'n70', 'n72'],
                'id': 'n88',
                'magnetic_type': 'I',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'rotation/D5d#',
                'symbol': 'D_5d'
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n22', 'n69', 'n71', 'n73'],
                'id': 'n89',
                'magnetic_type': 'I',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'rotation/D5h#',
                'symbol': 'D_5h'
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n23', 'n67', 'n74', 'n75'],
                'id': 'n90',
                'magnetic_type': 'II',
                'node': 'n17',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/C10-1p#',
                'symbol': "C_101'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n24', 'n68', 'n74', 'n76'],
                'id': 'n91',
                'magnetic_type': 'II',
                'node': 'n18',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5-1p#',
                'symbol': "D_51'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n25', 'n69', 'n74', 'n77'],
                'id': 'n92',
                'magnetic_type': 'II',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5-1p#',
                'symbol': "D_51'"
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n26', 'n70', 'n74', 'n78'],
                'id': 'n93',
                'magnetic_type': 'II',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/S10-1p#',
                'symbol': "S_101'"
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n27', 'n71', 'n74', 'n79'],
                'id': 'n94',
                'magnetic_type': 'II',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/C5h-1p#',
                'symbol': "C_5h1'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n28', 'n72', 'n74', 'n80'],
                'id': 'n95',
                'magnetic_type': 'II',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/C5v-1p#',
                'symbol': "C_5v1'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n29', 'n73', 'n74', 'n81'],
                'id': 'n96',
                'magnetic_type': 'II',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/C5v-1p#',
                'symbol': "C_5v1'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n30', 'n67', 'n76', 'n77'],
                'id': 'n97',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D10-C10#',
                'symbol': 'D_10(C_10)',
                'unitary': {'member': 0, 'node': 'n17'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n31', 'n68', 'n75', 'n77'],
                'id': 'n98',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D10-D5#',
                'symbol': 'D_10(D_5)',
                'unitary': {'member': 0, 'node': 'n18'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n32', 'n69', 'n75', 'n76'],
                'id': 'n99',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D10-D5#',
                'symbol': 'D_10(D_5)',
                'unitary': {'member': 0, 'node': 'n19'}
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n33', 'n67', 'n78', 'n79'],
                'id': 'n100',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/C10h-C10#',
                'symbol': 'C_10h(C_10)',
                'unitary': {'member': 0, 'node': 'n17'}
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n34', 'n70', 'n75', 'n79'],
                'id': 'n101',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/C10h-S10#',
                'symbol': 'C_10h(S_10)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n35', 'n71', 'n75', 'n78'],
                'id': 'n102',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/C10h-C5h#',
                'symbol': 'C_10h(C_5h)',
                'unitary': {'member': 0, 'node': 'n21'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n36', 'n67', 'n80', 'n81'],
                'id': 'n103',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/C10v-C10#',
                'symbol': 'C_10v(C_10)',
                'unitary': {'member': 0, 'node': 'n17'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n37', 'n72', 'n75', 'n81'],
                'id': 'n104',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/C10v-C5v#',
                'symbol': 'C_10v(C_5v)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n38', 'n73', 'n75', 'n80'],
                'id': 'n105',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/C10v-C5v#',
                'symbol': 'C_10v(C_5v)',
                'unitary': {'member': 0, 'node': 'n23'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n39', 'n68', 'n78', 'n81'],
                'id': 'n106',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5d-D5#',
                'symbol': 'D_5d(D_5)',
                'unitary': {'member': 0, 'node': 'n18'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n40', 'n70', 'n76', 'n81'],
                'id': 'n107',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5d-S10#',
                'symbol': 'D_5d(S_10)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n41', 'n73', 'n76', 'n78'],
                'id': 'n108',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5d-C5v#',
                'symbol': 'D_5d(C_5v)',
                'unitary': {'member': 0, 'node': 'n23'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n42', 'n68', 'n79', 'n80'],
                'id': 'n109',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5h-D5#',
                'symbol': 'D_5h(D_5)',
                'unitary': {'member': 0, 'node': 'n18'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n43', 'n71', 'n76', 'n80'],
                'id': 'n110',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5h-C5h#',
                'symbol': 'D_5h(C_5h)',
                'unitary': {'member': 0, 'node': 'n21'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n44', 'n72', 'n76', 'n79'],
                'id': 'n111',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5h-C5v#',
                'symbol': 'D_5h(C_5v)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n45', 'n69', 'n78', 'n80'],
                'id': 'n112',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5d-D5#',
                'symbol': 'D_5d(D_5)',
                'unitary': {'member': 0, 'node': 'n19'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n46', 'n70', 'n77', 'n80'],
                'id': 'n113',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5d-S10#',
                'symbol': 'D_5d(S_10)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n47', 'n72', 'n77', 'n78'],
                'id': 'n114',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5d-C5v#',
                'symbol': 'D_5d(C_5v)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n48', 'n69', 'n79', 'n81'],
                'id': 'n115',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5h-D5#',
                'symbol': 'D_5h(D_5)',
                'unitary': {'member': 0, 'node': 'n19'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n49', 'n71', 'n77', 'n81'],
                'id': 'n116',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5h-C5h#',
                'symbol': 'D_5h(C_5h)',
                'unitary': {'member': 0, 'node': 'n21'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n50', 'n73', 'n77', 'n79'],
                'id': 'n117',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n133',
                'order': 20,
                'record': 'magnetic/D5h-C5v#',
                'symbol': 'D_5h(C_5v)',
                'unitary': {'member': 0, 'node': 'n23'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n52', 'n83', 'n84', 'n85', 'n86', 'n87', 'n88', 'n89'],
                'id': 'n118',
                'magnetic_type': 'I',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'rotation/D10h#',
                'symbol': 'D_10h'
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n53', 'n83', 'n90', 'n91', 'n92', 'n97', 'n98', 'n99'],
                'id': 'n119',
                'magnetic_type': 'II',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D10-1p#',
                'symbol': "D_101'"
            },
            {
                'centralizer': 'n120',
                'class_size': 1,
                'covers': ['n54', 'n84', 'n90', 'n93', 'n94', 'n100', 'n101', 'n102'],
                'id': 'n120',
                'magnetic_type': 'II',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/C10h-1p#',
                'symbol': "C_10h1'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n55', 'n85', 'n90', 'n95', 'n96', 'n103', 'n104', 'n105'],
                'id': 'n121',
                'magnetic_type': 'II',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/C10v-1p#',
                'symbol': "C_10v1'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n56', 'n86', 'n91', 'n93', 'n96', 'n106', 'n107', 'n108'],
                'id': 'n122',
                'magnetic_type': 'II',
                'node': 'n27',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D5d-1p#',
                'symbol': "D_5d1'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n57', 'n87', 'n91', 'n94', 'n95', 'n109', 'n110', 'n111'],
                'id': 'n123',
                'magnetic_type': 'II',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D5h-1p#',
                'symbol': "D_5h1'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n58', 'n88', 'n92', 'n93', 'n95', 'n112', 'n113', 'n114'],
                'id': 'n124',
                'magnetic_type': 'II',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D5d-1p#',
                'symbol': "D_5d1'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n59', 'n89', 'n92', 'n94', 'n96', 'n115', 'n116', 'n117'],
                'id': 'n125',
                'magnetic_type': 'II',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D5h-1p#',
                'symbol': "D_5h1'"
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n60', 'n83', 'n100', 'n103', 'n106', 'n109', 'n112', 'n115'],
                'id': 'n126',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D10h-D10#',
                'symbol': 'D_10h(D_10)',
                'unitary': {'member': 0, 'node': 'n24'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n61', 'n84', 'n97', 'n103', 'n107', 'n110', 'n113', 'n116'],
                'id': 'n127',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D10h-C10h#',
                'symbol': 'D_10h(C_10h)',
                'unitary': {'member': 0, 'node': 'n25'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n62', 'n85', 'n97', 'n100', 'n108', 'n111', 'n114', 'n117'],
                'id': 'n128',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D10h-C10v#',
                'symbol': 'D_10h(C_10v)',
                'unitary': {'member': 0, 'node': 'n26'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n63', 'n86', 'n98', 'n101', 'n105', 'n109', 'n113', 'n117'],
                'id': 'n129',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D10h-D5d#',
                'symbol': 'D_10h(D_5d)',
                'unitary': {'member': 0, 'node': 'n27'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n64', 'n87', 'n98', 'n102', 'n104', 'n106', 'n114', 'n116'],
                'id': 'n130',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D10h-D5h#',
                'symbol': 'D_10h(D_5h)',
                'unitary': {'member': 0, 'node': 'n28'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n65', 'n88', 'n99', 'n101', 'n104', 'n107', 'n111', 'n115'],
                'id': 'n131',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D10h-D5d#',
                'symbol': 'D_10h(D_5d)',
                'unitary': {'member': 0, 'node': 'n29'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': ['n66', 'n89', 'n99', 'n102', 'n105', 'n108', 'n110', 'n112'],
                'id': 'n132',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n133',
                'order': 40,
                'record': 'magnetic/D10h-D5h#',
                'symbol': 'D_10h(D_5h)',
                'unitary': {'member': 0, 'node': 'n30'}
            },
            {
                'centralizer': 'n54',
                'class_size': 1,
                'covers': [
                    'n82',
                    'n118',
                    'n119',
                    'n120',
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
                    'n132'
                ],
                'id': 'n133',
                'magnetic_type': 'II',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n133',
                'order': 80,
                'record': 'magnetic/D10h-1p#',
                'symbol': "D_10h1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1g',
            'symmetrized_cube': [{'corepresentation': 'A1g', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2g',
            'symmetrized_cube': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'B1g',
            'symmetrized_cube': [{'corepresentation': 'B1g', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'B2g',
            'symmetrized_cube': [{'corepresentation': 'B2g', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E1g',
            'symmetrized_cube': [
                {'corepresentation': 'E1g', 'multiplicity': 1},
                {'corepresentation': 'E3g', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E2g',
            'symmetrized_cube': [
                {'corepresentation': 'E2g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E3g',
            'symmetrized_cube': [
                {'corepresentation': 'E1g', 'multiplicity': 1},
                {'corepresentation': 'E3g', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E4g',
            'symmetrized_cube': [
                {'corepresentation': 'E2g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1u',
            'symmetrized_cube': [{'corepresentation': 'A1u', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2u',
            'symmetrized_cube': [{'corepresentation': 'A2u', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'B1u',
            'symmetrized_cube': [{'corepresentation': 'B1u', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'B2u',
            'symmetrized_cube': [{'corepresentation': 'B2u', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E1u',
            'symmetrized_cube': [
                {'corepresentation': 'E1u', 'multiplicity': 1},
                {'corepresentation': 'E3u', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E2u',
            'symmetrized_cube': [
                {'corepresentation': 'E2u', 'multiplicity': 1},
                {'corepresentation': 'E4u', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E3u',
            'symmetrized_cube': [
                {'corepresentation': 'E1u', 'multiplicity': 1},
                {'corepresentation': 'E3u', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E4u',
            'symmetrized_cube': [
                {'corepresentation': 'E2u', 'multiplicity': 1},
                {'corepresentation': 'E4u', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E2g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/D10h#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2g',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'B1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'B2g',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 11, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 3, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 11, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 11, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 7, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E2g',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 7, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3g',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 11, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 3, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 11, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 11, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E4g',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2u',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'B1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'B2u',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 11, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 3, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 11, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 11, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 7, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E2u',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 7, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 5, '2,1': 3, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 7, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 7, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3u',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 11, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 8, '2,1': 3, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 11, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 11, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E4u',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 23, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 7, '1,3': 17, '2,1': 7, '2,2': 23, '3,1': 17},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 23, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 23, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 1, 2, 1, 2]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 17, '1,3': 0, '2,1': 0, '2,2': 43, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 17, '1,3': 33, '2,1': 17, '2,2': 43, '3,1': 33},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 17, '2,2': 43, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 43, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [3, 2, 4, 3, 2, 1, 1, 2, 3, 4, 2, 3]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [3, 4, 4, 2, 2, 0, 1, 1, 3, 3, 2]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [3, 0, 4, 0, 2, 0, 1, 0, 3, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [3, 0, 4, 0, 2, 0, 1, 0, 3, 0, 2]}
            }
        }
    ]
}
