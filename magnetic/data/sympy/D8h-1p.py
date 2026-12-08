# D8h-1p (D_8h1'): data/json/D8h-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A1g', 'A2g', 'B1g', 'B2g', 'E1g', 'E2g', 'E3g', 'A1u', 'A2u', 'B1u', 'B2u', 'E1u', 'E2u', 'E3u'],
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/7/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/9/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/10/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/11/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/13/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/15/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/16/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/17/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/18/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/19/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/20/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/21/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/22/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/23/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/24/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/25/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/26/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/27/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E2g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/31/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/32/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/33/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/34/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/38/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E2g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/42/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/43/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/44/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/45/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/49/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/50/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/50/couplings/2',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/52/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/52/couplings/2',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/53/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/56/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/57/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/57/couplings/2',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/59/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/59/couplings/2',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/60/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/60/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/60/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/61/couplings/1',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/62/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/65/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/66/couplings/1',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/67/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/67/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/67/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/68/couplings/1',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/69/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/69/couplings/2',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/70/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/74/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/74/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/75/couplings/1',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/76/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/76/couplings/2',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/77/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/78/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/79/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/80/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/81/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/82/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/83/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/84/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/85/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/86/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/87/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/88/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/89/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/90/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/94/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/98/couplings/0',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/99/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/99/couplings/2',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/100/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/101/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/101/couplings/2',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/102/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/102/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/102/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/103/couplings/1',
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
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/104/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D8h#/clebsch_gordan/products/104/couplings/2',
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
                Rational(1,1)
            ],
            [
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
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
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
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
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
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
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
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(0,1),
                Rational(0,1)
            ]
        ],
        'classes': [
            ['E'],
            ['C8'],
            ['C4'],
            ['C83'],
            ['C2'],
            ['C2p'],
            ['C2pp'],
            ['i'],
            ['sh'],
            ['S8'],
            ['S4'],
            ['S83'],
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
            ['A1u'],
            ['A2u'],
            ['B1u'],
            ['B2u'],
            ['E1u'],
            ['E2u'],
            ['E3u']
        ]
    },
    'corepresentations': [
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/0/couplings/0',
            'case': 'a',
            'irrep': 'A1g'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/14/couplings/0',
            'case': 'a',
            'irrep': 'A2g'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/27/couplings/0',
            'case': 'a',
            'irrep': 'B1g'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/39/couplings/0',
            'case': 'a',
            'irrep': 'B2g'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/50/couplings/0',
            'case': 'a',
            'irrep': 'E1g'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/60/couplings/0',
            'case': 'a',
            'irrep': 'E2g'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/69/couplings/0',
            'case': 'a',
            'irrep': 'E3g'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/77/couplings/0',
            'case': 'a',
            'irrep': 'A1u'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/84/couplings/0',
            'case': 'a',
            'irrep': 'A2u'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/90/couplings/0',
            'case': 'a',
            'irrep': 'B1u'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/95/couplings/0',
            'case': 'a',
            'irrep': 'B2u'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/99/couplings/0',
            'case': 'a',
            'irrep': 'E1u'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/102/couplings/0',
            'case': 'a',
            'irrep': 'E2u'
        },
        {
            'N': 'rotation/D8h#/clebsch_gordan/products/104/couplings/0',
            'case': 'a',
            'irrep': 'E3u'
        }
    ],
    'fusion': {
        'corepresentations': ['A1g', 'A2g', 'B1g', 'B2g', 'E1g', 'E2g', 'E3g', 'A1u', 'A2u', 'B1u', 'B2u', 'E1u', 'E2u', 'E3u'],
        'products': [
            {'a': 'A1g', 'b': 'A1g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2g', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B1g', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B2g', 'terms': [{'corepresentation': 'B2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E2g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E3g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A1u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B1u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B2u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E3u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B1g', 'terms': [{'corepresentation': 'B2g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B2g', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E2g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E3g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A1u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B1u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B2u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E3u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B1g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B2g', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E1g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E2g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E3g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'A1u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'A2u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B1u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B2u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E1u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E3u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'B2g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E1g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E2g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E3g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'A1u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'A2u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'B1u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'B2u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E1u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E3u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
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
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {'a': 'E1g', 'b': 'A1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'A2u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'B1u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'B2u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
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
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E2g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3g',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {'a': 'E2g', 'b': 'A1u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'E2g', 'b': 'A2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'E2g', 'b': 'B1u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'E2g', 'b': 'B2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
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
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {'a': 'E3g', 'b': 'A1u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'E3g', 'b': 'A2u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'E3g', 'b': 'B1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E3g', 'b': 'B2u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {
                'a': 'E3g',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3u',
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
            {'a': 'A2u', 'b': 'A2u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'B1u', 'terms': [{'corepresentation': 'B2g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'B2u', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E2u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E3u', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'B1u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'B2u', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E1u', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E2u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E3u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'B2u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E1u', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E2u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E3u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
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
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/D8h#',
        'abstract_type': 'Z_2 x Z_2 x Dih(16)',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'D_8h x Z_2^T'}],
        'centralizer': {'normalizer_index': 16, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': [64, 250],
        'hermann_mauguin': "8/mmm1'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D8#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D8h#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D8h#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D8h#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "D_16h1'"},
        'preimage': 'magnetic-double/2D8h-1p#',
        'symbol': "D_8h1'",
        'symmetry_number': 'rotation/D8h#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D8h#/subduction_basis',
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
                            {'e': Rational(1,1), 'exponents': '8,0'},
                            {'e': Rational(1,1), 'exponents': '0,8'}
                        ],
                        'degree': 8
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D8h#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D8h#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '4,0'},
                            {'e': Rational(1,1), 'exponents': '0,4'}
                        ],
                        'degree': 4
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D8h#/subduction_unitary/levels/1/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D8h#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '8,0'},
                            {'e': Rational(1,1), 'exponents': '0,8'}
                        ],
                        'degree': 8
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D8h#/subduction_unitary/levels/2/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D8h#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '8,0'},
                            {'e': Rational(1,1), 'exponents': '0,8'}
                        ],
                        'degree': 8
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D8h#/subduction_unitary/levels/3/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D8h#/subduction_unitary/levels/3/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '4,0'},
                            {'e': Rational(1,1), 'exponents': '0,4'}
                        ],
                        'degree': 4
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D8h#/subduction_unitary/levels/4/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D8h#/subduction_unitary/levels/4/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '8,0'},
                            {'e': Rational(1,1), 'exponents': '0,8'}
                        ],
                        'degree': 8
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D8h#/subduction_unitary/levels/5/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D8h#/subduction_unitary/levels/5/symmetric/generating_function/numerators/0/coefficients'
                }
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/g/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D8h#/subduction_o3/parities/u/table/4/A1g'
            }
        ],
        'rings': {
            'axial_even': 'rotation/D8#/invariants',
            'axial_odd': 'rotation/D8h#/invariants',
            'polar_even': 'rotation/D8h#/invariants',
            'polar_odd': 'rotation/D8h#/invariants'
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
                'rotation/D8h#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/0/polynomials'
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
                    'rotation/D8h#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/1/polynomials'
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
                    'rotation/D8h#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/2/polynomials'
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
                    'rotation/D8h#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D8h#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/D8h#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D8h-1p.json.gz',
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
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
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E2g',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1}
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
                    'electric': {'count': [1, 0, 1, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E3g',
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
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 8], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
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
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E2u',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 1},
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1}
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
                    'electric': {'count': [1, 0, 1, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E3u',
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
                    'electric': {'denominator': [2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 1, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 8], 'numerator': [2, 0, 2, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 1, 0, 1, 0, 0, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 3},
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1},
                        {'corepresentation': 'E1g', 'multiplicity': 2},
                        {'corepresentation': 'E2g', 'multiplicity': 2},
                        {'corepresentation': 'E3g', 'multiplicity': 1}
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
                    'electric': {'count': [3, 0, 7, 0, 10]},
                    'electric-toroidal': {'count': [0, 2, 0, 5, 0]},
                    'magnetic': {'count': [0, 4, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2, 8], 'numerator': [3, 0, 4, 0, 3, 0, 3, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 8], 'numerator': [0, 2, 0, 3, 0, 3, 0, 4, 0, 3]},
                    'magnetic': {'denominator': [2, 8], 'numerator': [0, 4, 0, 2, 0, 1, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 8], 'numerator': [0, 0, 3, 0, 1, 0, 2, 0, 4]}
                }
            }
        ]
    },
    'permutation_representations': 'rotation/D8h#/permutation_representations',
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
                'E3u': 0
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
                'E3u': 0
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
                'E3u': 0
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
                'E3u': 0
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
                'E3u': 0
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
                'E3g': 2,
                'E3u': 0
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
                'E2g': 2,
                'E2u': 0,
                'E3g': 2,
                'E3u': 0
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
                'E3u': 0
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
                'E3u': 0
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
                'E3u': 0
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
                'E3u': 1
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
                'E3u': 1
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
                'E3u': 2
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
                'E2u': 2,
                'E3g': 0,
                'E3u': 2
            }
        ]
    },
    'subduction_o3': 'rotation/D8h#/subduction_o3',
    'subgroup_lattice': {
        'nodes': [
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n168',
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n168',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n02',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n124',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n03',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n126',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n168',
                'order': 2,
                'record': 'rotation/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n168',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n06',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n124',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n07',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n126',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n08',
                'magnetic_type': 'II',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n168',
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n09',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n168',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n10',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n124',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n11',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n126',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n12',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n168',
                'order': 2,
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n13',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n168',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n14',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n124',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n15',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n126',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n16',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'rotation/C4#',
                'symbol': 'C_4'
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n01', 'n02'],
                'id': 'n17',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n157',
                'order': 4,
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n01', 'n03'],
                'id': 'n18',
                'magnetic_type': 'I',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n159',
                'order': 4,
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n19',
                'magnetic_type': 'I',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n20',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'rotation/S4#',
                'symbol': 'S_4'
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n01', 'n06'],
                'id': 'n21',
                'magnetic_type': 'I',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n157',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n01', 'n07'],
                'id': 'n22',
                'magnetic_type': 'I',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n159',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n23',
                'magnetic_type': 'I',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n02', 'n05', 'n06'],
                'id': 'n24',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n25',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n03', 'n05', 'n07'],
                'id': 'n26',
                'magnetic_type': 'I',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n01', 'n08', 'n09'],
                'id': 'n27',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n02', 'n08', 'n10'],
                'id': 'n28',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n03', 'n08', 'n11'],
                'id': 'n29',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n04', 'n08', 'n12'],
                'id': 'n30',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'magnetic/S2-1p#',
                'symbol': "S_21'"
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n05', 'n08', 'n13'],
                'id': 'n31',
                'magnetic_type': 'II',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n06', 'n08', 'n14'],
                'id': 'n32',
                'magnetic_type': 'II',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n07', 'n08', 'n15'],
                'id': 'n33',
                'magnetic_type': 'II',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n34',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'magnetic/C4-C2#',
                'symbol': 'C_4(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n01', 'n10'],
                'id': 'n35',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n157',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n02', 'n09', 'n10'],
                'id': 'n36',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n01', 'n11'],
                'id': 'n37',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n159',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n03', 'n09', 'n11'],
                'id': 'n38',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n01', 'n12', 'n13'],
                'id': 'n39',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n04', 'n09', 'n13'],
                'id': 'n40',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n05', 'n09', 'n12'],
                'id': 'n41',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n42',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n168',
                'order': 4,
                'record': 'magnetic/S4-C2#',
                'symbol': 'S_4(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n01', 'n14'],
                'id': 'n43',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n157',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n06', 'n09', 'n14'],
                'id': 'n44',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n01', 'n15'],
                'id': 'n45',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n159',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n07', 'n09', 'n15'],
                'id': 'n46',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n02', 'n12', 'n14'],
                'id': 'n47',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n04', 'n10', 'n14'],
                'id': 'n48',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n06', 'n10', 'n12'],
                'id': 'n49',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 2, 'node': 'n06'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n02', 'n13', 'n14'],
                'id': 'n50',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n05', 'n10', 'n14'],
                'id': 'n51',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n06', 'n10', 'n13'],
                'id': 'n52',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n124',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n03', 'n12', 'n15'],
                'id': 'n53',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n04', 'n11', 'n15'],
                'id': 'n54',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n07', 'n11', 'n12'],
                'id': 'n55',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 2, 'node': 'n07'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n03', 'n13', 'n15'],
                'id': 'n56',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n05', 'n11', 'n15'],
                'id': 'n57',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n07', 'n11', 'n13'],
                'id': 'n58',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n126',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n16'],
                'id': 'n59',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'rotation/C8#',
                'symbol': 'C_8'
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n16', 'n17'],
                'id': 'n60',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'rotation/D4#',
                'symbol': 'D_4'
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n16', 'n18'],
                'id': 'n61',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'rotation/D4#',
                'symbol': 'D_4'
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n16', 'n19', 'n20'],
                'id': 'n62',
                'magnetic_type': 'I',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'rotation/C4h#',
                'symbol': 'C_4h'
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n16'],
                'id': 'n63',
                'magnetic_type': 'I',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'rotation/S8#',
                'symbol': 'S_8'
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n16', 'n21'],
                'id': 'n64',
                'magnetic_type': 'I',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'rotation/C4v#',
                'symbol': 'C_4v'
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n16', 'n22'],
                'id': 'n65',
                'magnetic_type': 'I',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'rotation/C4v#',
                'symbol': 'C_4v'
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n17', 'n19', 'n21', 'n23', 'n24'],
                'id': 'n66',
                'magnetic_type': 'I',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'rotation/D2h#',
                'symbol': 'D_2h'
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n17', 'n20', 'n21'],
                'id': 'n67',
                'magnetic_type': 'I',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'rotation/D2d#',
                'symbol': 'D_2d'
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n18', 'n19', 'n22', 'n25', 'n26'],
                'id': 'n68',
                'magnetic_type': 'I',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'rotation/D2h#',
                'symbol': 'D_2h'
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n18', 'n20', 'n22'],
                'id': 'n69',
                'magnetic_type': 'I',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'rotation/D2d#',
                'symbol': 'D_2d'
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n16', 'n27', 'n34'],
                'id': 'n70',
                'magnetic_type': 'II',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/C4-1p#',
                'symbol': "C_41'"
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n17', 'n27', 'n28', 'n35', 'n36'],
                'id': 'n71',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'magnetic/D2-1p#',
                'symbol': "D_21'"
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n18', 'n27', 'n29', 'n37', 'n38'],
                'id': 'n72',
                'magnetic_type': 'II',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'magnetic/D2-1p#',
                'symbol': "D_21'"
            },
            {
                'centralizer': 'n168',
                'class_size': 1,
                'covers': ['n19', 'n27', 'n30', 'n31', 'n39', 'n40', 'n41'],
                'id': 'n73',
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n20', 'n27', 'n42'],
                'id': 'n74',
                'magnetic_type': 'II',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/S4-1p#',
                'symbol': "S_41'"
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n21', 'n27', 'n32', 'n43', 'n44'],
                'id': 'n75',
                'magnetic_type': 'II',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n22', 'n27', 'n33', 'n45', 'n46'],
                'id': 'n76',
                'magnetic_type': 'II',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n23', 'n28', 'n30', 'n32', 'n47', 'n48', 'n49'],
                'id': 'n77',
                'magnetic_type': 'II',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n124',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n24', 'n28', 'n31', 'n32', 'n50', 'n51', 'n52'],
                'id': 'n78',
                'magnetic_type': 'II',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n124',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n25', 'n29', 'n30', 'n33', 'n53', 'n54', 'n55'],
                'id': 'n79',
                'magnetic_type': 'II',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n126',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n26', 'n29', 'n31', 'n33', 'n56', 'n57', 'n58'],
                'id': 'n80',
                'magnetic_type': 'II',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n126',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n16'],
                'id': 'n81',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/C8-C4#',
                'symbol': 'C_8(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n16', 'n35'],
                'id': 'n82',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n17', 'n34', 'n35'],
                'id': 'n83',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'magnetic/D4-D2#',
                'symbol': 'D_4(D_2)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n16', 'n37'],
                'id': 'n84',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n18', 'n34', 'n37'],
                'id': 'n85',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'magnetic/D4-D2#',
                'symbol': 'D_4(D_2)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n16', 'n39', 'n42'],
                'id': 'n86',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/C4h-C4#',
                'symbol': 'C_4h(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n19', 'n34', 'n42'],
                'id': 'n87',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/C4h-C2h#',
                'symbol': 'C_4h(C_2h)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n20', 'n34', 'n39'],
                'id': 'n88',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/C4h-S4#',
                'symbol': 'C_4h(S_4)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n16'],
                'id': 'n89',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/S8-C4#',
                'symbol': 'S_8(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n16', 'n43'],
                'id': 'n90',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n21', 'n34', 'n43'],
                'id': 'n91',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'magnetic/C4v-C2v#',
                'symbol': 'C_4v(C_2v)',
                'unitary': {'member': 0, 'node': 'n13'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n16', 'n45'],
                'id': 'n92',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n168',
                'order': 8,
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n22', 'n34', 'n45'],
                'id': 'n93',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'magnetic/C4v-C2v#',
                'symbol': 'C_4v(C_2v)',
                'unitary': {'member': 0, 'node': 'n14'}
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n17', 'n39', 'n43', 'n47', 'n50'],
                'id': 'n94',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n19', 'n35', 'n43', 'n48', 'n51'],
                'id': 'n95',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n21', 'n35', 'n39', 'n49', 'n52'],
                'id': 'n96',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n13'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n23', 'n36', 'n40', 'n44', 'n48', 'n50', 'n52'],
                'id': 'n97',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n124',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n15'}
            },
            {
                'centralizer': 'n124',
                'class_size': 4,
                'covers': ['n24', 'n36', 'n41', 'n44', 'n47', 'n49', 'n51'],
                'id': 'n98',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n124',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n16'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n17', 'n42', 'n43'],
                'id': 'n99',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'magnetic/D2d-D2#',
                'symbol': 'D_2d(D_2)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n20', 'n35', 'n43'],
                'id': 'n100',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n21', 'n35', 'n42'],
                'id': 'n101',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n157',
                'order': 8,
                'record': 'magnetic/D2d-C2v#',
                'symbol': 'D_2d(C_2v)',
                'unitary': {'member': 1, 'node': 'n13'}
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n18', 'n39', 'n45', 'n53', 'n56'],
                'id': 'n102',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n19', 'n37', 'n45', 'n54', 'n57'],
                'id': 'n103',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n22', 'n37', 'n39', 'n55', 'n58'],
                'id': 'n104',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n14'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n25', 'n38', 'n40', 'n46', 'n54', 'n56', 'n58'],
                'id': 'n105',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n126',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n17'}
            },
            {
                'centralizer': 'n126',
                'class_size': 4,
                'covers': ['n26', 'n38', 'n41', 'n46', 'n53', 'n55', 'n57'],
                'id': 'n106',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n126',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n18'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n18', 'n42', 'n45'],
                'id': 'n107',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'magnetic/D2d-D2#',
                'symbol': 'D_2d(D_2)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n20', 'n37', 'n45'],
                'id': 'n108',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n22', 'n37', 'n42'],
                'id': 'n109',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n159',
                'order': 8,
                'record': 'magnetic/D2d-C2v#',
                'symbol': 'D_2d(C_2v)',
                'unitary': {'member': 1, 'node': 'n14'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n59', 'n60', 'n61'],
                'id': 'n110',
                'magnetic_type': 'I',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'rotation/D8#',
                'symbol': 'D_8'
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n59', 'n62', 'n63'],
                'id': 'n111',
                'magnetic_type': 'I',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'rotation/C8h#',
                'symbol': 'C_8h'
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n59', 'n64', 'n65'],
                'id': 'n112',
                'magnetic_type': 'I',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'rotation/C8v#',
                'symbol': 'C_8v'
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n60', 'n62', 'n64', 'n66', 'n67'],
                'id': 'n113',
                'magnetic_type': 'I',
                'node': 'n33',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'rotation/D4h#',
                'symbol': 'D_4h'
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n60', 'n63', 'n65'],
                'id': 'n114',
                'magnetic_type': 'I',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'rotation/D4d#',
                'symbol': 'D_4d'
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n61', 'n62', 'n65', 'n68', 'n69'],
                'id': 'n115',
                'magnetic_type': 'I',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'rotation/D4h#',
                'symbol': 'D_4h'
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n61', 'n63', 'n64'],
                'id': 'n116',
                'magnetic_type': 'I',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'rotation/D4d#',
                'symbol': 'D_4d'
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n59', 'n70', 'n81'],
                'id': 'n117',
                'magnetic_type': 'II',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/C8-1p#',
                'symbol': "C_81'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n60', 'n70', 'n71', 'n82', 'n83'],
                'id': 'n118',
                'magnetic_type': 'II',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4-1p#',
                'symbol': "D_41'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n61', 'n70', 'n72', 'n84', 'n85'],
                'id': 'n119',
                'magnetic_type': 'II',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4-1p#',
                'symbol': "D_41'"
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n62', 'n70', 'n73', 'n74', 'n86', 'n87', 'n88'],
                'id': 'n120',
                'magnetic_type': 'II',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/C4h-1p#',
                'symbol': "C_4h1'"
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n63', 'n70', 'n89'],
                'id': 'n121',
                'magnetic_type': 'II',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/S8-1p#',
                'symbol': "S_81'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n64', 'n70', 'n75', 'n90', 'n91'],
                'id': 'n122',
                'magnetic_type': 'II',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/C4v-1p#',
                'symbol': "C_4v1'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n65', 'n70', 'n76', 'n92', 'n93'],
                'id': 'n123',
                'magnetic_type': 'II',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/C4v-1p#',
                'symbol': "C_4v1'"
            },
            {
                'centralizer': 'n124',
                'class_size': 2,
                'covers': ['n66', 'n71', 'n73', 'n75', 'n77', 'n78', 'n94', 'n95', 'n96', 'n97', 'n98'],
                'id': 'n124',
                'magnetic_type': 'II',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n157',
                'order': 16,
                'record': 'magnetic/D2h-1p#',
                'symbol': "D_2h1'"
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n67', 'n71', 'n74', 'n75', 'n99', 'n100', 'n101'],
                'id': 'n125',
                'magnetic_type': 'II',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n157',
                'order': 16,
                'record': 'magnetic/D2d-1p#',
                'symbol': "D_2d1'"
            },
            {
                'centralizer': 'n126',
                'class_size': 2,
                'covers': ['n68', 'n72', 'n73', 'n76', 'n79', 'n80', 'n102', 'n103', 'n104', 'n105', 'n106'],
                'id': 'n126',
                'magnetic_type': 'II',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n159',
                'order': 16,
                'record': 'magnetic/D2h-1p#',
                'symbol': "D_2h1'"
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n69', 'n72', 'n74', 'n76', 'n107', 'n108', 'n109'],
                'id': 'n127',
                'magnetic_type': 'II',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n159',
                'order': 16,
                'record': 'magnetic/D2d-1p#',
                'symbol': "D_2d1'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n59', 'n82', 'n84'],
                'id': 'n128',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D8-C8#',
                'symbol': 'D_8(C_8)',
                'unitary': {'member': 0, 'node': 'n19'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n60', 'n81', 'n84'],
                'id': 'n129',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D8-D4#',
                'symbol': 'D_8(D_4)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n61', 'n81', 'n82'],
                'id': 'n130',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D8-D4#',
                'symbol': 'D_8(D_4)',
                'unitary': {'member': 0, 'node': 'n21'}
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n59', 'n86', 'n89'],
                'id': 'n131',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/C8h-C8#',
                'symbol': 'C_8h(C_8)',
                'unitary': {'member': 0, 'node': 'n19'}
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n62', 'n81', 'n89'],
                'id': 'n132',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/C8h-C4h#',
                'symbol': 'C_8h(C_4h)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n63', 'n81', 'n86'],
                'id': 'n133',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/C8h-S8#',
                'symbol': 'C_8h(S_8)',
                'unitary': {'member': 0, 'node': 'n23'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n59', 'n90', 'n92'],
                'id': 'n134',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/C8v-C8#',
                'symbol': 'C_8v(C_8)',
                'unitary': {'member': 0, 'node': 'n19'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n64', 'n81', 'n92'],
                'id': 'n135',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/C8v-C4v#',
                'symbol': 'C_8v(C_4v)',
                'unitary': {'member': 0, 'node': 'n24'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n65', 'n81', 'n90'],
                'id': 'n136',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/C8v-C4v#',
                'symbol': 'C_8v(C_4v)',
                'unitary': {'member': 0, 'node': 'n25'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n60', 'n86', 'n90', 'n94', 'n99'],
                'id': 'n137',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4h-D4#',
                'symbol': 'D_4h(D_4)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n62', 'n82', 'n90', 'n95', 'n100'],
                'id': 'n138',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4h-C4h#',
                'symbol': 'D_4h(C_4h)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n64', 'n82', 'n86', 'n96', 'n101'],
                'id': 'n139',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4h-C4v#',
                'symbol': 'D_4h(C_4v)',
                'unitary': {'member': 0, 'node': 'n24'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n66', 'n83', 'n87', 'n91', 'n95', 'n99', 'n101'],
                'id': 'n140',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n157',
                'order': 16,
                'record': 'magnetic/D4h-D2h#',
                'symbol': 'D_4h(D_2h)',
                'unitary': {'member': 0, 'node': 'n26'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n67', 'n83', 'n88', 'n91', 'n94', 'n96', 'n100'],
                'id': 'n141',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n157',
                'order': 16,
                'record': 'magnetic/D4h-D2d#',
                'symbol': 'D_4h(D_2d)',
                'unitary': {'member': 0, 'node': 'n27'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n60', 'n89', 'n92'],
                'id': 'n142',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4d-D4#',
                'symbol': 'D_4d(D_4)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n63', 'n82', 'n92'],
                'id': 'n143',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4d-S8#',
                'symbol': 'D_4d(S_8)',
                'unitary': {'member': 0, 'node': 'n23'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n65', 'n82', 'n89'],
                'id': 'n144',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4d-C4v#',
                'symbol': 'D_4d(C_4v)',
                'unitary': {'member': 0, 'node': 'n25'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n61', 'n86', 'n92', 'n102', 'n107'],
                'id': 'n145',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4h-D4#',
                'symbol': 'D_4h(D_4)',
                'unitary': {'member': 0, 'node': 'n21'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n62', 'n84', 'n92', 'n103', 'n108'],
                'id': 'n146',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4h-C4h#',
                'symbol': 'D_4h(C_4h)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n65', 'n84', 'n86', 'n104', 'n109'],
                'id': 'n147',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4h-C4v#',
                'symbol': 'D_4h(C_4v)',
                'unitary': {'member': 0, 'node': 'n25'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n68', 'n85', 'n87', 'n93', 'n103', 'n107', 'n109'],
                'id': 'n148',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': False,
                'normalizer': 'n159',
                'order': 16,
                'record': 'magnetic/D4h-D2h#',
                'symbol': 'D_4h(D_2h)',
                'unitary': {'member': 0, 'node': 'n28'}
            },
            {
                'centralizer': 'n73',
                'class_size': 2,
                'covers': ['n69', 'n85', 'n88', 'n93', 'n102', 'n104', 'n108'],
                'id': 'n149',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': False,
                'normalizer': 'n159',
                'order': 16,
                'record': 'magnetic/D4h-D2d#',
                'symbol': 'D_4h(D_2d)',
                'unitary': {'member': 0, 'node': 'n29'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n61', 'n89', 'n90'],
                'id': 'n150',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4d-D4#',
                'symbol': 'D_4d(D_4)',
                'unitary': {'member': 0, 'node': 'n21'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n63', 'n84', 'n90'],
                'id': 'n151',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4d-S8#',
                'symbol': 'D_4d(S_8)',
                'unitary': {'member': 0, 'node': 'n23'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n64', 'n84', 'n89'],
                'id': 'n152',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n168',
                'order': 16,
                'record': 'magnetic/D4d-C4v#',
                'symbol': 'D_4d(C_4v)',
                'unitary': {'member': 0, 'node': 'n24'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n110', 'n111', 'n112', 'n113', 'n114', 'n115', 'n116'],
                'id': 'n153',
                'magnetic_type': 'I',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'rotation/D8h#',
                'symbol': 'D_8h'
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n110', 'n117', 'n118', 'n119', 'n128', 'n129', 'n130'],
                'id': 'n154',
                'magnetic_type': 'II',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D8-1p#',
                'symbol': "D_81'"
            },
            {
                'centralizer': 'n155',
                'class_size': 1,
                'covers': ['n111', 'n117', 'n120', 'n121', 'n131', 'n132', 'n133'],
                'id': 'n155',
                'magnetic_type': 'II',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/C8h-1p#',
                'symbol': "C_8h1'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n112', 'n117', 'n122', 'n123', 'n134', 'n135', 'n136'],
                'id': 'n156',
                'magnetic_type': 'II',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/C8v-1p#',
                'symbol': "C_8v1'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n113', 'n118', 'n120', 'n122', 'n124', 'n125', 'n137', 'n138', 'n139', 'n140', 'n141'],
                'id': 'n157',
                'magnetic_type': 'II',
                'node': 'n33',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D4h-1p#',
                'symbol': "D_4h1'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n114', 'n118', 'n121', 'n123', 'n142', 'n143', 'n144'],
                'id': 'n158',
                'magnetic_type': 'II',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D4d-1p#',
                'symbol': "D_4d1'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n115', 'n119', 'n120', 'n123', 'n126', 'n127', 'n145', 'n146', 'n147', 'n148', 'n149'],
                'id': 'n159',
                'magnetic_type': 'II',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D4h-1p#',
                'symbol': "D_4h1'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n116', 'n119', 'n121', 'n122', 'n150', 'n151', 'n152'],
                'id': 'n160',
                'magnetic_type': 'II',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D4d-1p#',
                'symbol': "D_4d1'"
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n110', 'n131', 'n134', 'n137', 'n142', 'n145', 'n150'],
                'id': 'n161',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D8h-D8#',
                'symbol': 'D_8h(D_8)',
                'unitary': {'member': 0, 'node': 'n30'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n111', 'n128', 'n134', 'n138', 'n143', 'n146', 'n151'],
                'id': 'n162',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D8h-C8h#',
                'symbol': 'D_8h(C_8h)',
                'unitary': {'member': 0, 'node': 'n31'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n112', 'n128', 'n131', 'n139', 'n144', 'n147', 'n152'],
                'id': 'n163',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D8h-C8v#',
                'symbol': 'D_8h(C_8v)',
                'unitary': {'member': 0, 'node': 'n32'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n113', 'n129', 'n132', 'n135', 'n142', 'n146', 'n152'],
                'id': 'n164',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D8h-D4h#',
                'symbol': 'D_8h(D_4h)',
                'unitary': {'member': 0, 'node': 'n33'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n114', 'n129', 'n133', 'n136', 'n137', 'n147', 'n151'],
                'id': 'n165',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D8h-D4d#',
                'symbol': 'D_8h(D_4d)',
                'unitary': {'member': 0, 'node': 'n34'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n115', 'n130', 'n132', 'n136', 'n138', 'n144', 'n150'],
                'id': 'n166',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D8h-D4h#',
                'symbol': 'D_8h(D_4h)',
                'unitary': {'member': 0, 'node': 'n35'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': ['n116', 'n130', 'n133', 'n135', 'n139', 'n143', 'n145'],
                'id': 'n167',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n168',
                'order': 32,
                'record': 'magnetic/D8h-D4d#',
                'symbol': 'D_8h(D_4d)',
                'unitary': {'member': 0, 'node': 'n36'}
            },
            {
                'centralizer': 'n73',
                'class_size': 1,
                'covers': [
                    'n153',
                    'n154',
                    'n155',
                    'n156',
                    'n157',
                    'n158',
                    'n159',
                    'n160',
                    'n161',
                    'n162',
                    'n163',
                    'n164',
                    'n165',
                    'n166',
                    'n167'
                ],
                'id': 'n168',
                'magnetic_type': 'II',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n168',
                'order': 64,
                'record': 'magnetic/D8h-1p#',
                'symbol': "D_8h1'"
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
            'symmetrized_cube': [{'corepresentation': 'E2g', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'B1g', 'multiplicity': 1},
                {'corepresentation': 'B2g', 'multiplicity': 1}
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
            'symmetrized_cube': [{'corepresentation': 'E2u', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'B1g', 'multiplicity': 1},
                {'corepresentation': 'B2g', 'multiplicity': 1}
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
                {'corepresentation': 'E2g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/D8h#/character_table/irreps',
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 1, 0, 0, 1, 1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 1, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 6, '2,1': 3, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 8, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E2g',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 2, 2, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 1, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 2]}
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
            'level': 'E3g',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 1, 0, 0, 1, 1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 1, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 1, 0, 0, 1, 1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 1, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 6, '2,1': 3, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 8, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E2u',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 2, 2, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 1, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 0, 0, 2]}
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
            'level': 'E3u',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 1, 0, 0, 1, 1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [1, 1, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [1, 0, 1, 0, 0, 0, 1]}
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
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [2, 1, 2, 1, 0, 0, 1, 2, 1, 2]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [2, 2, 2, 0, 0, 0, 1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [2, 0, 2, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [2, 0, 2, 0, 0, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 17, '1,3': 0, '2,1': 0, '2,2': 44, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 17, '1,3': 34, '2,1': 17, '2,2': 44, '3,1': 34},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 17, '2,2': 44, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 20, '2,1': 0, '2,2': 44, '3,1': 20},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 8], 'numerator': [3, 2, 4, 3, 3, 3, 3, 4, 2, 3]},
                'axial_odd': {'denominator': [2, 2, 8], 'numerator': [3, 4, 4, 2, 3, 1, 3, 3, 2]},
                'polar_even': {'denominator': [2, 2, 8], 'numerator': [3, 0, 4, 0, 3, 0, 3, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 8], 'numerator': [3, 0, 4, 0, 3, 0, 3, 0, 2]}
            }
        }
    ]
}
