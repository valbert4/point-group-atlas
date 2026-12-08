# D12h-1p (D_12h1'): data/json/D12h-1p.json as a Python dict of SymPy values.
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
            'E5g',
            'A1u',
            'A2u',
            'B1u',
            'B2u',
            'E1u',
            'E2u',
            'E3u',
            'E4u',
            'E5u'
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E5g',
                'couplings': [
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/9/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/10/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/11/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/13/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/15/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1g',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/17/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/18/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/19/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/20/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/21/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/22/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/23/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E5g',
                'couplings': [
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/25/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/26/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/27/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/28/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/29/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/30/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/31/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/32/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2g',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/34/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/35/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E2g',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E5g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/41/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/42/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/43/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/44/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/50/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1g',
                'couplings': [
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E2g',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E3g',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E5g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/56/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/57/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/58/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/59/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/65/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/66/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/66/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/67/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/68/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/69/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E5g',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/70/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/70/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/71/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/74/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/75/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/75/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/76/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/77/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/78/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/79/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/79/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/80/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/80/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/81/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E4g',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/82/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/82/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E5g',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/83/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/84/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/87/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/88/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/89/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/89/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/90/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/91/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/91/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2g',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/92/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/93/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/93/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/93/couplings/3',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/94/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E5g',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/95/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/96/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/99/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/100/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/101/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/102/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/102/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/102/couplings/3',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/103/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3g',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/104/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/105/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/105/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/105/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E5g',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/106/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/106/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/107/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/108/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/109/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/111/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/111/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/112/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/112/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/113/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/113/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/114/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/114/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/114/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4g',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/115/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E5g',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/116/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/116/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/116/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'A1u',
                'couplings': [
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'A2u',
                'couplings': [
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/118/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'B1u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/119/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'B2u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/120/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/121/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/121/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/121/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/122/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/122/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/123/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/123/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/124/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/124/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5g',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'A1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/125/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/125/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/125/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/126/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/127/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/128/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/129/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/130/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/131/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/132/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/133/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1u',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/134/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/135/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/136/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/137/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/138/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/139/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/140/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/141/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2u',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/142/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/143/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/144/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/146/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/148/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/149/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/150/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E1u',
                'couplings': [
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/151/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E2u',
                'couplings': [
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/152/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E3u',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/153/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/154/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/155/couplings/0',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/156/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/156/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/156/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/157/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/157/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/158/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/158/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/159/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/159/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/160/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/160/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/160/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/161/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/161/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/161/couplings/2',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/162/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/162/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E4u',
                'couplings': [
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/163/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/163/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/163/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2u',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/164/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/164/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/165/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/165/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/165/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/165/couplings/3',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/166/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/166/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3u',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/167/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/167/couplings/1',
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
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/168/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/168/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/168/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4u',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/169/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/169/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5u',
                'b': 'E5u',
                'couplings': [
                    {
                        'c': 'A1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/170/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/170/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D12h#/clebsch_gordan/products/170/couplings/2',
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
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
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
                Rational(1,1),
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
                Rational(1,1),
                Rational(-1,1),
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
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-1,1),
                Rational(0,1),
                Rational(1,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-2,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-2,1),
                Rational(-1,1),
                Rational(1,1),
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
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-1,1),
                Rational(0,1),
                Rational(1,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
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
                Rational(1,1),
                Rational(-1,1),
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
                Rational(1,1),
                Rational(-1,1),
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
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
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
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-2,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(2,1),
                Rational(1,1),
                Rational(-1,1),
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
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(1,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(1,1),
                Rational(0,1),
                Rational(-1,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(0,1),
                Rational(0,1)
            ]
        ],
        'classes': [
            ['E'],
            ['C12'],
            ['C6'],
            ['C4'],
            ['C3'],
            ['C125'],
            ['C2'],
            ['C2p'],
            ['C2pp'],
            ['i'],
            ['sh'],
            ['S12'],
            ['S6'],
            ['S4'],
            ['S3'],
            ['S125'],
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
            ['E5g'],
            ['A1u'],
            ['A2u'],
            ['B1u'],
            ['B2u'],
            ['E1u'],
            ['E2u'],
            ['E3u'],
            ['E4u'],
            ['E5u']
        ]
    },
    'corepresentations': [
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/0/couplings/0',
            'case': 'a',
            'irrep': 'A1g'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/18/couplings/0',
            'case': 'a',
            'irrep': 'A2g'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/35/couplings/0',
            'case': 'a',
            'irrep': 'B1g'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/51/couplings/0',
            'case': 'a',
            'irrep': 'B2g'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/66/couplings/0',
            'case': 'a',
            'irrep': 'E1g'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/80/couplings/0',
            'case': 'a',
            'irrep': 'E2g'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/93/couplings/0',
            'case': 'a',
            'irrep': 'E3g'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/105/couplings/0',
            'case': 'a',
            'irrep': 'E4g'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/116/couplings/0',
            'case': 'a',
            'irrep': 'E5g'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/126/couplings/0',
            'case': 'a',
            'irrep': 'A1u'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/135/couplings/0',
            'case': 'a',
            'irrep': 'A2u'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/143/couplings/0',
            'case': 'a',
            'irrep': 'B1u'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/150/couplings/0',
            'case': 'a',
            'irrep': 'B2u'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/156/couplings/0',
            'case': 'a',
            'irrep': 'E1u'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/161/couplings/0',
            'case': 'a',
            'irrep': 'E2u'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/165/couplings/0',
            'case': 'a',
            'irrep': 'E3u'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/168/couplings/0',
            'case': 'a',
            'irrep': 'E4u'
        },
        {
            'N': 'rotation/D12h#/clebsch_gordan/products/170/couplings/0',
            'case': 'a',
            'irrep': 'E5u'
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
            'E5u'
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
            {'a': 'A1g', 'b': 'E5g', 'terms': [{'corepresentation': 'E5g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A1u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B1u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'B2u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E3u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E4u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E5u', 'terms': [{'corepresentation': 'E5u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B1g', 'terms': [{'corepresentation': 'B2g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B2g', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E2g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E3g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E4g', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E5g', 'terms': [{'corepresentation': 'E5g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A1u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B1u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'B2u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E3u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E4u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E5u', 'terms': [{'corepresentation': 'E5u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B1g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B2g', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E1g', 'terms': [{'corepresentation': 'E5g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E2g', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E3g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E4g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E5g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'A1u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'A2u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B1u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'B2u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E1u', 'terms': [{'corepresentation': 'E5u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E2u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E3u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E4u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'B1g', 'b': 'E5u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'B2g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E1g', 'terms': [{'corepresentation': 'E5g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E2g', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E3g', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E4g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E5g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'A1u', 'terms': [{'corepresentation': 'B2u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'A2u', 'terms': [{'corepresentation': 'B1u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'B1u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'B2u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E1u', 'terms': [{'corepresentation': 'E5u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E2u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E3u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E4u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'B2g', 'b': 'E5u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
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
                    {'corepresentation': 'E3g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E5g',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {'a': 'E1g', 'b': 'A1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'A2u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'B1u', 'terms': [{'corepresentation': 'E5u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'B2u', 'terms': [{'corepresentation': 'E5u', 'multiplicity': 1}]},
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
                    {'corepresentation': 'E3u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1g',
                'b': 'E5u',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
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
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E4g',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E5g',
                'terms': [
                    {'corepresentation': 'E3g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {'a': 'E2g', 'b': 'A1u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'E2g', 'b': 'A2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'E2g', 'b': 'B1u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'E2g', 'b': 'B2u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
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
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E5u',
                'terms': [
                    {'corepresentation': 'E3u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E4g',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E5g',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {'a': 'E3g', 'b': 'A1u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'E3g', 'b': 'A2u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'E3g', 'b': 'B1u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
            {'a': 'E3g', 'b': 'B2u', 'terms': [{'corepresentation': 'E3u', 'multiplicity': 1}]},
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
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3g',
                'b': 'E5u',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E4g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E5g',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {'a': 'E4g', 'b': 'A1u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'E4g', 'b': 'A2u', 'terms': [{'corepresentation': 'E4u', 'multiplicity': 1}]},
            {'a': 'E4g', 'b': 'B1u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'E4g', 'b': 'B2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {
                'a': 'E4g',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'E3u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4g',
                'b': 'E5u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E5g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {'a': 'E5g', 'b': 'A1u', 'terms': [{'corepresentation': 'E5u', 'multiplicity': 1}]},
            {'a': 'E5g', 'b': 'A2u', 'terms': [{'corepresentation': 'E5u', 'multiplicity': 1}]},
            {'a': 'E5g', 'b': 'B1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E5g', 'b': 'B2u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {
                'a': 'E5g',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'E3u', 'multiplicity': 1},
                    {'corepresentation': 'E5u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'E2u', 'multiplicity': 1},
                    {'corepresentation': 'E4u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5g',
                'b': 'E5u',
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
            {'a': 'A1u', 'b': 'E5u', 'terms': [{'corepresentation': 'E5g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'A2u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'B1u', 'terms': [{'corepresentation': 'B2g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'B2u', 'terms': [{'corepresentation': 'B1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E2u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E3u', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E4u', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E5u', 'terms': [{'corepresentation': 'E5g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'B1u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'B2u', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E1u', 'terms': [{'corepresentation': 'E5g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E2u', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E3u', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E4u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B1u', 'b': 'E5u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'B2u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E1u', 'terms': [{'corepresentation': 'E5g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E2u', 'terms': [{'corepresentation': 'E4g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E3u', 'terms': [{'corepresentation': 'E3g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E4u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'B2u', 'b': 'E5u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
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
                    {'corepresentation': 'E3g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1u',
                'b': 'E5u',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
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
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E5u',
                'terms': [
                    {'corepresentation': 'E3g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E3u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E5g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3u',
                'b': 'E5u',
                'terms': [
                    {'corepresentation': 'E2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E4u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E4g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4u',
                'b': 'E5u',
                'terms': [
                    {'corepresentation': 'E1g', 'multiplicity': 1},
                    {'corepresentation': 'E3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5u',
                'b': 'E5u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/D12h#',
        'abstract_type': 'Z_2 x Z_2 x Dih(24)',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'D_12h x Z_2^T'}],
        'centralizer': {'normalizer_index': 24, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': [96, 207],
        'hermann_mauguin': "12/mmm1'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D12#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D12h#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D12h#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D12h#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "D_24h1'"},
        'preimage': 'magnetic-double/2D12h-1p#',
        'symbol': "D_12h1'",
        'symmetry_number': 'rotation/D12h#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D12h#/subduction_basis',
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
                            {'e': Rational(1,1), 'exponents': '12,0'},
                            {'e': Rational(1,1), 'exponents': '0,12'}
                        ],
                        'degree': 12
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D12h#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D12h#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '6,0'},
                            {'e': Rational(1,1), 'exponents': '0,6'}
                        ],
                        'degree': 6
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D12h#/subduction_unitary/levels/1/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D12h#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '4,0'},
                            {'e': Rational(1,1), 'exponents': '0,4'}
                        ],
                        'degree': 4
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D12h#/subduction_unitary/levels/2/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D12h#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '3,0'},
                            {'e': Rational(1,1), 'exponents': '0,3'}
                        ],
                        'degree': 3
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D12h#/subduction_unitary/levels/3/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D12h#/subduction_unitary/levels/3/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E5g',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '12,0'},
                            {'e': Rational(1,1), 'exponents': '0,12'}
                        ],
                        'degree': 12
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D12h#/subduction_unitary/levels/4/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D12h#/subduction_unitary/levels/4/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '12,0'},
                            {'e': Rational(1,1), 'exponents': '0,12'}
                        ],
                        'degree': 12
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D12h#/subduction_unitary/levels/5/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D12h#/subduction_unitary/levels/5/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '6,0'},
                            {'e': Rational(1,1), 'exponents': '0,6'}
                        ],
                        'degree': 6
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D12h#/subduction_unitary/levels/6/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D12h#/subduction_unitary/levels/6/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '4,0'},
                            {'e': Rational(1,1), 'exponents': '0,4'}
                        ],
                        'degree': 4
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D12h#/subduction_unitary/levels/7/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D12h#/subduction_unitary/levels/7/symmetric/generating_function/numerators/0/coefficients'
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
                            {'e': Rational(1,1), 'exponents': '6,0'},
                            {'e': Rational(1,1), 'exponents': '0,6'}
                        ],
                        'degree': 6
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D12h#/subduction_unitary/levels/8/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D12h#/subduction_unitary/levels/8/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E5u',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '12,0'},
                            {'e': Rational(1,1), 'exponents': '0,12'}
                        ],
                        'degree': 12
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D12h#/subduction_unitary/levels/9/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D12h#/subduction_unitary/levels/9/symmetric/generating_function/numerators/0/coefficients'
                }
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D12h#/subduction_o3/parities/g/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D12h#/subduction_o3/parities/u/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D12h#/subduction_o3/parities/g/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D12h#/subduction_o3/parities/u/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D12h#/subduction_o3/parities/g/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D12h#/subduction_o3/parities/u/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D12h#/subduction_o3/parities/g/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D12h#/subduction_o3/parities/u/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D12h#/subduction_o3/parities/g/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D12h#/subduction_o3/parities/u/table/4/A1g'
            }
        ],
        'rings': {
            'axial_even': 'rotation/D12#/invariants',
            'axial_odd': 'rotation/D12h#/invariants',
            'polar_even': 'rotation/D12h#/invariants',
            'polar_odd': 'rotation/D12h#/invariants'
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
                'rotation/D12h#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D12h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D12h#/invariants/vector_pairs/0/polynomials'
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
                    'rotation/D12h#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D12h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D12h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D12h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D12h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D12h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D12h#/invariants/vector_pairs/1/polynomials'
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
                    'rotation/D12h#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D12h#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D12h#/invariants/vector_pairs/2/polynomials'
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
                    'rotation/D12h#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D12h#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/D12h#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D12h-1p.json.gz',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 6, 'odd': 1},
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
                    'electric': {'denominator': [2, 12], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5g',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 12], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 6, 'odd': 1},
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
                    'electric': {'denominator': [2, 12], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5u',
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
                    'electric': {'denominator': [2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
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
                    'electric': {'denominator': [2, 12], 'numerator': [3, 0, 4, 0, 2, 0, 0, 0, 1, 0, 3, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 12], 'numerator': [0, 2, 0, 3, 0, 1, 0, 0, 0, 2, 0, 4, 0, 3]},
                    'magnetic': {'denominator': [2, 12], 'numerator': [0, 4, 0, 2, 0, 0, 0, 0, 0, 1, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 12], 'numerator': [0, 0, 3, 0, 1, 0, 0, 0, 0, 0, 2, 0, 4]}
                }
            }
        ]
    },
    'permutation_representations': 'rotation/D12h#/permutation_representations',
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
                'E4u': 0,
                'E5g': 0,
                'E5u': 0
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
                'E4u': 0,
                'E5g': 0,
                'E5u': 0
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
                'E4u': 0,
                'E5g': 0,
                'E5u': 0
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
                'E4u': 0,
                'E5g': 0,
                'E5u': 0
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
                'E4u': 0,
                'E5g': 0,
                'E5u': 0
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
                'E4g': 1,
                'E4u': 0,
                'E5g': 1,
                'E5u': 0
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
                'E4g': 1,
                'E4u': 0,
                'E5g': 1,
                'E5u': 0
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
                'E4u': 0,
                'E5g': 0,
                'E5u': 0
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
                'E4u': 0,
                'E5g': 0,
                'E5u': 0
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
                'E4u': 0,
                'E5g': 0,
                'E5u': 0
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
                'E4u': 0,
                'E5g': 0,
                'E5u': 0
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
                'E4u': 1,
                'E5g': 0,
                'E5u': 0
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
                'E4u': 1,
                'E5g': 0,
                'E5u': 1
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
                'E4u': 1,
                'E5g': 0,
                'E5u': 1
            }
        ]
    },
    'subduction_o3': 'rotation/D12h#/subduction_o3',
    'subgroup_lattice': {
        'nodes': [
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n235',
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n235',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n02',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n165',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n03',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n167',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n235',
                'order': 2,
                'record': 'rotation/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n235',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n06',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n165',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n07',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n167',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n08',
                'magnetic_type': 'II',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n235',
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n09',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n235',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n10',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n165',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n11',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n167',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n12',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n235',
                'order': 2,
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n13',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n235',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n14',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n165',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n15',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n167',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n16',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n235',
                'order': 3,
                'record': 'rotation/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n17',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'rotation/C4#',
                'symbol': 'C_4'
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n01', 'n02'],
                'id': 'n18',
                'magnetic_type': 'I',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n219',
                'order': 4,
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n01', 'n03'],
                'id': 'n19',
                'magnetic_type': 'I',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n219',
                'order': 4,
                'record': 'rotation/D2#',
                'symbol': 'D_2'
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n20',
                'magnetic_type': 'I',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n21',
                'magnetic_type': 'I',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'rotation/S4#',
                'symbol': 'S_4'
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n01', 'n06'],
                'id': 'n22',
                'magnetic_type': 'I',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n219',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n01', 'n07'],
                'id': 'n23',
                'magnetic_type': 'I',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n219',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n24',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n02', 'n05', 'n06'],
                'id': 'n25',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n26',
                'magnetic_type': 'I',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n03', 'n05', 'n07'],
                'id': 'n27',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n01', 'n08', 'n09'],
                'id': 'n28',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n02', 'n08', 'n10'],
                'id': 'n29',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n03', 'n08', 'n11'],
                'id': 'n30',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n04', 'n08', 'n12'],
                'id': 'n31',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'magnetic/S2-1p#',
                'symbol': "S_21'"
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n05', 'n08', 'n13'],
                'id': 'n32',
                'magnetic_type': 'II',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n06', 'n08', 'n14'],
                'id': 'n33',
                'magnetic_type': 'II',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n07', 'n08', 'n15'],
                'id': 'n34',
                'magnetic_type': 'II',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n35',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'magnetic/C4-C2#',
                'symbol': 'C_4(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n01', 'n10'],
                'id': 'n36',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n219',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n02', 'n09', 'n10'],
                'id': 'n37',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n01', 'n11'],
                'id': 'n38',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n219',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n03', 'n09', 'n11'],
                'id': 'n39',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n01', 'n12', 'n13'],
                'id': 'n40',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n04', 'n09', 'n13'],
                'id': 'n41',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n05', 'n09', 'n12'],
                'id': 'n42',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n43',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n235',
                'order': 4,
                'record': 'magnetic/S4-C2#',
                'symbol': 'S_4(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n01', 'n14'],
                'id': 'n44',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n219',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n06', 'n09', 'n14'],
                'id': 'n45',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n01', 'n15'],
                'id': 'n46',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n219',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n07', 'n09', 'n15'],
                'id': 'n47',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n02', 'n12', 'n14'],
                'id': 'n48',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n04', 'n10', 'n14'],
                'id': 'n49',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n06', 'n10', 'n12'],
                'id': 'n50',
                'magnetic_type': 'III',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 3, 'node': 'n06'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n02', 'n13', 'n14'],
                'id': 'n51',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n05', 'n10', 'n14'],
                'id': 'n52',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n06', 'n10', 'n13'],
                'id': 'n53',
                'magnetic_type': 'III',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n165',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n03', 'n12', 'n15'],
                'id': 'n54',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n04', 'n11', 'n15'],
                'id': 'n55',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n07', 'n11', 'n12'],
                'id': 'n56',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 3, 'node': 'n07'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n03', 'n13', 'n15'],
                'id': 'n57',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n05', 'n11', 'n15'],
                'id': 'n58',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n07', 'n11', 'n13'],
                'id': 'n59',
                'magnetic_type': 'III',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n167',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n01', 'n16'],
                'id': 'n60',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n235',
                'order': 6,
                'record': 'rotation/C6#',
                'symbol': 'C_6'
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n02', 'n16'],
                'id': 'n61',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n224',
                'order': 6,
                'record': 'rotation/D3#',
                'symbol': 'D_3'
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n03', 'n16'],
                'id': 'n62',
                'magnetic_type': 'I',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n226',
                'order': 6,
                'record': 'rotation/D3#',
                'symbol': 'D_3'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n04', 'n16'],
                'id': 'n63',
                'magnetic_type': 'I',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n235',
                'order': 6,
                'record': 'rotation/S6#',
                'symbol': 'S_6'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n05', 'n16'],
                'id': 'n64',
                'magnetic_type': 'I',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n235',
                'order': 6,
                'record': 'rotation/C3h#',
                'symbol': 'C_3h'
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n06', 'n16'],
                'id': 'n65',
                'magnetic_type': 'I',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n224',
                'order': 6,
                'record': 'rotation/C3v#',
                'symbol': 'C_3v'
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n07', 'n16'],
                'id': 'n66',
                'magnetic_type': 'I',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n226',
                'order': 6,
                'record': 'rotation/C3v#',
                'symbol': 'C_3v'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n08', 'n16'],
                'id': 'n67',
                'magnetic_type': 'II',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n235',
                'order': 6,
                'record': 'magnetic/C3-1p#',
                'symbol': "C_31'"
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n09', 'n16'],
                'id': 'n68',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n235',
                'order': 6,
                'record': 'magnetic/C6-C3#',
                'symbol': 'C_6(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n10', 'n16'],
                'id': 'n69',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n224',
                'order': 6,
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n11', 'n16'],
                'id': 'n70',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n226',
                'order': 6,
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n12', 'n16'],
                'id': 'n71',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n235',
                'order': 6,
                'record': 'magnetic/S6-C3#',
                'symbol': 'S_6(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n13', 'n16'],
                'id': 'n72',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n235',
                'order': 6,
                'record': 'magnetic/C3h-C3#',
                'symbol': 'C_3h(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n14', 'n16'],
                'id': 'n73',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n224',
                'order': 6,
                'record': 'magnetic/C3v-C3#',
                'symbol': 'C_3v(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n15', 'n16'],
                'id': 'n74',
                'magnetic_type': 'III',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n226',
                'order': 6,
                'record': 'magnetic/C3v-C3#',
                'symbol': 'C_3v(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n17', 'n18', 'n19'],
                'id': 'n75',
                'magnetic_type': 'I',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'rotation/D4#',
                'symbol': 'D_4'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n17', 'n20', 'n21'],
                'id': 'n76',
                'magnetic_type': 'I',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n235',
                'order': 8,
                'record': 'rotation/C4h#',
                'symbol': 'C_4h'
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n17', 'n22', 'n23'],
                'id': 'n77',
                'magnetic_type': 'I',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'rotation/C4v#',
                'symbol': 'C_4v'
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n18', 'n20', 'n22', 'n24', 'n25'],
                'id': 'n78',
                'magnetic_type': 'I',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'rotation/D2h#',
                'symbol': 'D_2h'
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n18', 'n21', 'n23'],
                'id': 'n79',
                'magnetic_type': 'I',
                'node': 'n31',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'rotation/D2d#',
                'symbol': 'D_2d'
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n19', 'n20', 'n23', 'n26', 'n27'],
                'id': 'n80',
                'magnetic_type': 'I',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'rotation/D2h#',
                'symbol': 'D_2h'
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n19', 'n21', 'n22'],
                'id': 'n81',
                'magnetic_type': 'I',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'rotation/D2d#',
                'symbol': 'D_2d'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n17', 'n28', 'n35'],
                'id': 'n82',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n235',
                'order': 8,
                'record': 'magnetic/C4-1p#',
                'symbol': "C_41'"
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n18', 'n28', 'n29', 'n36', 'n37'],
                'id': 'n83',
                'magnetic_type': 'II',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2-1p#',
                'symbol': "D_21'"
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n19', 'n28', 'n30', 'n38', 'n39'],
                'id': 'n84',
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2-1p#',
                'symbol': "D_21'"
            },
            {
                'centralizer': 'n235',
                'class_size': 1,
                'covers': ['n20', 'n28', 'n31', 'n32', 'n40', 'n41', 'n42'],
                'id': 'n85',
                'magnetic_type': 'II',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n235',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n21', 'n28', 'n43'],
                'id': 'n86',
                'magnetic_type': 'II',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n235',
                'order': 8,
                'record': 'magnetic/S4-1p#',
                'symbol': "S_41'"
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n22', 'n28', 'n33', 'n44', 'n45'],
                'id': 'n87',
                'magnetic_type': 'II',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n23', 'n28', 'n34', 'n46', 'n47'],
                'id': 'n88',
                'magnetic_type': 'II',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n24', 'n29', 'n31', 'n33', 'n48', 'n49', 'n50'],
                'id': 'n89',
                'magnetic_type': 'II',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n165',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n25', 'n29', 'n32', 'n33', 'n51', 'n52', 'n53'],
                'id': 'n90',
                'magnetic_type': 'II',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n165',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n26', 'n30', 'n31', 'n34', 'n54', 'n55', 'n56'],
                'id': 'n91',
                'magnetic_type': 'II',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n167',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n27', 'n30', 'n32', 'n34', 'n57', 'n58', 'n59'],
                'id': 'n92',
                'magnetic_type': 'II',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n167',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n17', 'n36', 'n38'],
                'id': 'n93',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n18', 'n35', 'n38'],
                'id': 'n94',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D4-D2#',
                'symbol': 'D_4(D_2)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n19', 'n35', 'n36'],
                'id': 'n95',
                'magnetic_type': 'III',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D4-D2#',
                'symbol': 'D_4(D_2)',
                'unitary': {'member': 1, 'node': 'n11'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n17', 'n40', 'n43'],
                'id': 'n96',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n235',
                'order': 8,
                'record': 'magnetic/C4h-C4#',
                'symbol': 'C_4h(C_4)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n20', 'n35', 'n43'],
                'id': 'n97',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n235',
                'order': 8,
                'record': 'magnetic/C4h-C2h#',
                'symbol': 'C_4h(C_2h)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n21', 'n35', 'n40'],
                'id': 'n98',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n235',
                'order': 8,
                'record': 'magnetic/C4h-S4#',
                'symbol': 'C_4h(S_4)',
                'unitary': {'member': 0, 'node': 'n13'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n17', 'n44', 'n46'],
                'id': 'n99',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'member': 0, 'node': 'n09'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n22', 'n35', 'n46'],
                'id': 'n100',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/C4v-C2v#',
                'symbol': 'C_4v(C_2v)',
                'unitary': {'member': 0, 'node': 'n14'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n23', 'n35', 'n44'],
                'id': 'n101',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/C4v-C2v#',
                'symbol': 'C_4v(C_2v)',
                'unitary': {'member': 1, 'node': 'n15'}
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n18', 'n40', 'n44', 'n48', 'n51'],
                'id': 'n102',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n20', 'n36', 'n44', 'n49', 'n52'],
                'id': 'n103',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n22', 'n36', 'n40', 'n50', 'n53'],
                'id': 'n104',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n14'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n24', 'n37', 'n41', 'n45', 'n49', 'n51', 'n53'],
                'id': 'n105',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n165',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n16'}
            },
            {
                'centralizer': 'n165',
                'class_size': 6,
                'covers': ['n25', 'n37', 'n42', 'n45', 'n48', 'n50', 'n52'],
                'id': 'n106',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n165',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n17'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n18', 'n43', 'n46'],
                'id': 'n107',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2d-D2#',
                'symbol': 'D_2d(D_2)',
                'unitary': {'member': 0, 'node': 'n10'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n21', 'n36', 'n46'],
                'id': 'n108',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'member': 0, 'node': 'n13'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n23', 'n36', 'n43'],
                'id': 'n109',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2d-C2v#',
                'symbol': 'D_2d(C_2v)',
                'unitary': {'member': 1, 'node': 'n15'}
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n19', 'n40', 'n46', 'n54', 'n57'],
                'id': 'n110',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2h-D2#',
                'symbol': 'D_2h(D_2)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n20', 'n38', 'n46', 'n55', 'n58'],
                'id': 'n111',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n23', 'n38', 'n40', 'n56', 'n59'],
                'id': 'n112',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n15'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n26', 'n39', 'n41', 'n47', 'n55', 'n57', 'n59'],
                'id': 'n113',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n167',
                'order': 8,
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n18'}
            },
            {
                'centralizer': 'n167',
                'class_size': 6,
                'covers': ['n27', 'n39', 'n42', 'n47', 'n54', 'n56', 'n58'],
                'id': 'n114',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n167',
                'order': 8,
                'record': 'magnetic/D2h-C2v#',
                'symbol': 'D_2h(C_2v)',
                'unitary': {'member': 0, 'node': 'n19'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n19', 'n43', 'n44'],
                'id': 'n115',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2d-D2#',
                'symbol': 'D_2d(D_2)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n21', 'n38', 'n44'],
                'id': 'n116',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'member': 0, 'node': 'n13'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n22', 'n38', 'n43'],
                'id': 'n117',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n219',
                'order': 8,
                'record': 'magnetic/D2d-C2v#',
                'symbol': 'D_2d(C_2v)',
                'unitary': {'member': 2, 'node': 'n14'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n17', 'n60'],
                'id': 'n118',
                'magnetic_type': 'I',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'rotation/C12#',
                'symbol': 'C_12'
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n18', 'n60', 'n61'],
                'id': 'n119',
                'magnetic_type': 'I',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'rotation/D6#',
                'symbol': 'D_6'
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n19', 'n60', 'n62'],
                'id': 'n120',
                'magnetic_type': 'I',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'rotation/D6#',
                'symbol': 'D_6'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n20', 'n60', 'n63', 'n64'],
                'id': 'n121',
                'magnetic_type': 'I',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'rotation/C6h#',
                'symbol': 'C_6h'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n21', 'n60'],
                'id': 'n122',
                'magnetic_type': 'I',
                'node': 'n38',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'rotation/S12#',
                'symbol': 'S_12'
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n22', 'n60', 'n65'],
                'id': 'n123',
                'magnetic_type': 'I',
                'node': 'n39',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'rotation/C6v#',
                'symbol': 'C_6v'
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n23', 'n60', 'n66'],
                'id': 'n124',
                'magnetic_type': 'I',
                'node': 'n40',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'rotation/C6v#',
                'symbol': 'C_6v'
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n24', 'n61', 'n63', 'n65'],
                'id': 'n125',
                'magnetic_type': 'I',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'rotation/D3d#',
                'symbol': 'D_3d'
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n25', 'n61', 'n64', 'n65'],
                'id': 'n126',
                'magnetic_type': 'I',
                'node': 'n42',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'rotation/D3h#',
                'symbol': 'D_3h'
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n26', 'n62', 'n63', 'n66'],
                'id': 'n127',
                'magnetic_type': 'I',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'rotation/D3d#',
                'symbol': 'D_3d'
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n27', 'n62', 'n64', 'n66'],
                'id': 'n128',
                'magnetic_type': 'I',
                'node': 'n44',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'rotation/D3h#',
                'symbol': 'D_3h'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n28', 'n60', 'n67', 'n68'],
                'id': 'n129',
                'magnetic_type': 'II',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/C6-1p#',
                'symbol': "C_61'"
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n29', 'n61', 'n67', 'n69'],
                'id': 'n130',
                'magnetic_type': 'II',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'magnetic/D3-1p#',
                'symbol': "D_31'"
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n30', 'n62', 'n67', 'n70'],
                'id': 'n131',
                'magnetic_type': 'II',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'magnetic/D3-1p#',
                'symbol': "D_31'"
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n31', 'n63', 'n67', 'n71'],
                'id': 'n132',
                'magnetic_type': 'II',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/S6-1p#',
                'symbol': "S_61'"
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n32', 'n64', 'n67', 'n72'],
                'id': 'n133',
                'magnetic_type': 'II',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/C3h-1p#',
                'symbol': "C_3h1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n33', 'n65', 'n67', 'n73'],
                'id': 'n134',
                'magnetic_type': 'II',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'magnetic/C3v-1p#',
                'symbol': "C_3v1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n34', 'n66', 'n67', 'n74'],
                'id': 'n135',
                'magnetic_type': 'II',
                'node': 'n26',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'magnetic/C3v-1p#',
                'symbol': "C_3v1'"
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n35', 'n60'],
                'id': 'n136',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/C12-C6#',
                'symbol': 'C_12(C_6)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n36', 'n60', 'n69'],
                'id': 'n137',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/D6-C6#',
                'symbol': 'D_6(C_6)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n37', 'n61', 'n68', 'n69'],
                'id': 'n138',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'magnetic/D6-D3#',
                'symbol': 'D_6(D_3)',
                'unitary': {'member': 0, 'node': 'n21'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n38', 'n60', 'n70'],
                'id': 'n139',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/D6-C6#',
                'symbol': 'D_6(C_6)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n39', 'n62', 'n68', 'n70'],
                'id': 'n140',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'magnetic/D6-D3#',
                'symbol': 'D_6(D_3)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n40', 'n60', 'n71', 'n72'],
                'id': 'n141',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/C6h-C6#',
                'symbol': 'C_6h(C_6)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n41', 'n63', 'n68', 'n72'],
                'id': 'n142',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/C6h-S6#',
                'symbol': 'C_6h(S_6)',
                'unitary': {'member': 0, 'node': 'n23'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n42', 'n64', 'n68', 'n71'],
                'id': 'n143',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/C6h-C3h#',
                'symbol': 'C_6h(C_3h)',
                'unitary': {'member': 0, 'node': 'n24'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n43', 'n60'],
                'id': 'n144',
                'magnetic_type': 'III',
                'node': 'n38',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/S12-C6#',
                'symbol': 'S_12(C_6)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n44', 'n60', 'n73'],
                'id': 'n145',
                'magnetic_type': 'III',
                'node': 'n39',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/C6v-C6#',
                'symbol': 'C_6v(C_6)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n45', 'n65', 'n68', 'n73'],
                'id': 'n146',
                'magnetic_type': 'III',
                'node': 'n39',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'magnetic/C6v-C3v#',
                'symbol': 'C_6v(C_3v)',
                'unitary': {'member': 0, 'node': 'n25'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n46', 'n60', 'n74'],
                'id': 'n147',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': True,
                'normalizer': 'n235',
                'order': 12,
                'record': 'magnetic/C6v-C6#',
                'symbol': 'C_6v(C_6)',
                'unitary': {'member': 0, 'node': 'n20'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n47', 'n66', 'n68', 'n74'],
                'id': 'n148',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'magnetic/C6v-C3v#',
                'symbol': 'C_6v(C_3v)',
                'unitary': {'member': 0, 'node': 'n26'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n48', 'n61', 'n71', 'n73'],
                'id': 'n149',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'magnetic/D3d-D3#',
                'symbol': 'D_3d(D_3)',
                'unitary': {'member': 0, 'node': 'n21'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n49', 'n63', 'n69', 'n73'],
                'id': 'n150',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'magnetic/D3d-S6#',
                'symbol': 'D_3d(S_6)',
                'unitary': {'member': 0, 'node': 'n23'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n50', 'n65', 'n69', 'n71'],
                'id': 'n151',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'magnetic/D3d-C3v#',
                'symbol': 'D_3d(C_3v)',
                'unitary': {'member': 1, 'node': 'n25'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n51', 'n61', 'n72', 'n73'],
                'id': 'n152',
                'magnetic_type': 'III',
                'node': 'n42',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'magnetic/D3h-D3#',
                'symbol': 'D_3h(D_3)',
                'unitary': {'member': 0, 'node': 'n21'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n52', 'n64', 'n69', 'n73'],
                'id': 'n153',
                'magnetic_type': 'III',
                'node': 'n42',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'magnetic/D3h-C3h#',
                'symbol': 'D_3h(C_3h)',
                'unitary': {'member': 0, 'node': 'n24'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n53', 'n65', 'n69', 'n72'],
                'id': 'n154',
                'magnetic_type': 'III',
                'node': 'n42',
                'normal': False,
                'normalizer': 'n224',
                'order': 12,
                'record': 'magnetic/D3h-C3v#',
                'symbol': 'D_3h(C_3v)',
                'unitary': {'member': 0, 'node': 'n25'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n54', 'n62', 'n71', 'n74'],
                'id': 'n155',
                'magnetic_type': 'III',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'magnetic/D3d-D3#',
                'symbol': 'D_3d(D_3)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n55', 'n63', 'n70', 'n74'],
                'id': 'n156',
                'magnetic_type': 'III',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'magnetic/D3d-S6#',
                'symbol': 'D_3d(S_6)',
                'unitary': {'member': 0, 'node': 'n23'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n56', 'n66', 'n70', 'n71'],
                'id': 'n157',
                'magnetic_type': 'III',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'magnetic/D3d-C3v#',
                'symbol': 'D_3d(C_3v)',
                'unitary': {'member': 1, 'node': 'n26'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n57', 'n62', 'n72', 'n74'],
                'id': 'n158',
                'magnetic_type': 'III',
                'node': 'n44',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'magnetic/D3h-D3#',
                'symbol': 'D_3h(D_3)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n58', 'n64', 'n70', 'n74'],
                'id': 'n159',
                'magnetic_type': 'III',
                'node': 'n44',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'magnetic/D3h-C3h#',
                'symbol': 'D_3h(C_3h)',
                'unitary': {'member': 0, 'node': 'n24'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n59', 'n66', 'n70', 'n72'],
                'id': 'n160',
                'magnetic_type': 'III',
                'node': 'n44',
                'normal': False,
                'normalizer': 'n226',
                'order': 12,
                'record': 'magnetic/D3h-C3v#',
                'symbol': 'D_3h(C_3v)',
                'unitary': {'member': 0, 'node': 'n26'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n75', 'n76', 'n77', 'n78', 'n79', 'n80', 'n81'],
                'id': 'n161',
                'magnetic_type': 'I',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'rotation/D4h#',
                'symbol': 'D_4h'
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n75', 'n82', 'n83', 'n84', 'n93', 'n94', 'n95'],
                'id': 'n162',
                'magnetic_type': 'II',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D4-1p#',
                'symbol': "D_41'"
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n76', 'n82', 'n85', 'n86', 'n96', 'n97', 'n98'],
                'id': 'n163',
                'magnetic_type': 'II',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n235',
                'order': 16,
                'record': 'magnetic/C4h-1p#',
                'symbol': "C_4h1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n77', 'n82', 'n87', 'n88', 'n99', 'n100', 'n101'],
                'id': 'n164',
                'magnetic_type': 'II',
                'node': 'n29',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/C4v-1p#',
                'symbol': "C_4v1'"
            },
            {
                'centralizer': 'n165',
                'class_size': 3,
                'covers': ['n78', 'n83', 'n85', 'n87', 'n89', 'n90', 'n102', 'n103', 'n104', 'n105', 'n106'],
                'id': 'n165',
                'magnetic_type': 'II',
                'node': 'n30',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D2h-1p#',
                'symbol': "D_2h1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n79', 'n83', 'n86', 'n88', 'n107', 'n108', 'n109'],
                'id': 'n166',
                'magnetic_type': 'II',
                'node': 'n31',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D2d-1p#',
                'symbol': "D_2d1'"
            },
            {
                'centralizer': 'n167',
                'class_size': 3,
                'covers': ['n80', 'n84', 'n85', 'n88', 'n91', 'n92', 'n110', 'n111', 'n112', 'n113', 'n114'],
                'id': 'n167',
                'magnetic_type': 'II',
                'node': 'n32',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D2h-1p#',
                'symbol': "D_2h1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n81', 'n84', 'n86', 'n87', 'n115', 'n116', 'n117'],
                'id': 'n168',
                'magnetic_type': 'II',
                'node': 'n33',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D2d-1p#',
                'symbol': "D_2d1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n75', 'n96', 'n99', 'n102', 'n107', 'n110', 'n115'],
                'id': 'n169',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D4h-D4#',
                'symbol': 'D_4h(D_4)',
                'unitary': {'member': 0, 'node': 'n27'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n76', 'n93', 'n99', 'n103', 'n108', 'n111', 'n116'],
                'id': 'n170',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D4h-C4h#',
                'symbol': 'D_4h(C_4h)',
                'unitary': {'member': 0, 'node': 'n28'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n77', 'n93', 'n96', 'n104', 'n109', 'n112', 'n117'],
                'id': 'n171',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D4h-C4v#',
                'symbol': 'D_4h(C_4v)',
                'unitary': {'member': 0, 'node': 'n29'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n78', 'n94', 'n97', 'n100', 'n107', 'n111', 'n117'],
                'id': 'n172',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D4h-D2h#',
                'symbol': 'D_4h(D_2h)',
                'unitary': {'member': 0, 'node': 'n30'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n79', 'n94', 'n98', 'n101', 'n102', 'n112', 'n116'],
                'id': 'n173',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D4h-D2d#',
                'symbol': 'D_4h(D_2d)',
                'unitary': {'member': 0, 'node': 'n31'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n80', 'n95', 'n97', 'n101', 'n103', 'n109', 'n115'],
                'id': 'n174',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D4h-D2h#',
                'symbol': 'D_4h(D_2h)',
                'unitary': {'member': 1, 'node': 'n32'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': ['n81', 'n95', 'n98', 'n100', 'n104', 'n108', 'n110'],
                'id': 'n175',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n219',
                'order': 16,
                'record': 'magnetic/D4h-D2d#',
                'symbol': 'D_4h(D_2d)',
                'unitary': {'member': 1, 'node': 'n33'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n75', 'n118', 'n119', 'n120'],
                'id': 'n176',
                'magnetic_type': 'I',
                'node': 'n46',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'rotation/D12#',
                'symbol': 'D_12'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n76', 'n118', 'n121', 'n122'],
                'id': 'n177',
                'magnetic_type': 'I',
                'node': 'n47',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'rotation/C12h#',
                'symbol': 'C_12h'
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n77', 'n118', 'n123', 'n124'],
                'id': 'n178',
                'magnetic_type': 'I',
                'node': 'n48',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'rotation/C12v#',
                'symbol': 'C_12v'
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n78', 'n119', 'n121', 'n123', 'n125', 'n126'],
                'id': 'n179',
                'magnetic_type': 'I',
                'node': 'n49',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'rotation/D6h#',
                'symbol': 'D_6h'
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n79', 'n119', 'n122', 'n124'],
                'id': 'n180',
                'magnetic_type': 'I',
                'node': 'n50',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'rotation/D6d#',
                'symbol': 'D_6d'
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n80', 'n120', 'n121', 'n124', 'n127', 'n128'],
                'id': 'n181',
                'magnetic_type': 'I',
                'node': 'n51',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'rotation/D6h#',
                'symbol': 'D_6h'
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n81', 'n120', 'n122', 'n123'],
                'id': 'n182',
                'magnetic_type': 'I',
                'node': 'n52',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'rotation/D6d#',
                'symbol': 'D_6d'
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n82', 'n118', 'n129', 'n136'],
                'id': 'n183',
                'magnetic_type': 'II',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/C12-1p#',
                'symbol': "C_121'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n83', 'n119', 'n129', 'n130', 'n137', 'n138'],
                'id': 'n184',
                'magnetic_type': 'II',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6-1p#',
                'symbol': "D_61'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n84', 'n120', 'n129', 'n131', 'n139', 'n140'],
                'id': 'n185',
                'magnetic_type': 'II',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6-1p#',
                'symbol': "D_61'"
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n85', 'n121', 'n129', 'n132', 'n133', 'n141', 'n142', 'n143'],
                'id': 'n186',
                'magnetic_type': 'II',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/C6h-1p#',
                'symbol': "C_6h1'"
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n86', 'n122', 'n129', 'n144'],
                'id': 'n187',
                'magnetic_type': 'II',
                'node': 'n38',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/S12-1p#',
                'symbol': "S_121'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n87', 'n123', 'n129', 'n134', 'n145', 'n146'],
                'id': 'n188',
                'magnetic_type': 'II',
                'node': 'n39',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/C6v-1p#',
                'symbol': "C_6v1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n88', 'n124', 'n129', 'n135', 'n147', 'n148'],
                'id': 'n189',
                'magnetic_type': 'II',
                'node': 'n40',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/C6v-1p#',
                'symbol': "C_6v1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n89', 'n125', 'n130', 'n132', 'n134', 'n149', 'n150', 'n151'],
                'id': 'n190',
                'magnetic_type': 'II',
                'node': 'n41',
                'normal': False,
                'normalizer': 'n224',
                'order': 24,
                'record': 'magnetic/D3d-1p#',
                'symbol': "D_3d1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n90', 'n126', 'n130', 'n133', 'n134', 'n152', 'n153', 'n154'],
                'id': 'n191',
                'magnetic_type': 'II',
                'node': 'n42',
                'normal': False,
                'normalizer': 'n224',
                'order': 24,
                'record': 'magnetic/D3h-1p#',
                'symbol': "D_3h1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n91', 'n127', 'n131', 'n132', 'n135', 'n155', 'n156', 'n157'],
                'id': 'n192',
                'magnetic_type': 'II',
                'node': 'n43',
                'normal': False,
                'normalizer': 'n226',
                'order': 24,
                'record': 'magnetic/D3d-1p#',
                'symbol': "D_3d1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n92', 'n128', 'n131', 'n133', 'n135', 'n158', 'n159', 'n160'],
                'id': 'n193',
                'magnetic_type': 'II',
                'node': 'n44',
                'normal': False,
                'normalizer': 'n226',
                'order': 24,
                'record': 'magnetic/D3h-1p#',
                'symbol': "D_3h1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n93', 'n118', 'n137', 'n139'],
                'id': 'n194',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D12-C12#',
                'symbol': 'D_12(C_12)',
                'unitary': {'member': 0, 'node': 'n34'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n94', 'n119', 'n136', 'n139'],
                'id': 'n195',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D12-D6#',
                'symbol': 'D_12(D_6)',
                'unitary': {'member': 0, 'node': 'n35'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n95', 'n120', 'n136', 'n137'],
                'id': 'n196',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D12-D6#',
                'symbol': 'D_12(D_6)',
                'unitary': {'member': 0, 'node': 'n36'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n96', 'n118', 'n141', 'n144'],
                'id': 'n197',
                'magnetic_type': 'III',
                'node': 'n47',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/C12h-C12#',
                'symbol': 'C_12h(C_12)',
                'unitary': {'member': 0, 'node': 'n34'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n97', 'n121', 'n136', 'n144'],
                'id': 'n198',
                'magnetic_type': 'III',
                'node': 'n47',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/C12h-C6h#',
                'symbol': 'C_12h(C_6h)',
                'unitary': {'member': 0, 'node': 'n37'}
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n98', 'n122', 'n136', 'n141'],
                'id': 'n199',
                'magnetic_type': 'III',
                'node': 'n47',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/C12h-S12#',
                'symbol': 'C_12h(S_12)',
                'unitary': {'member': 0, 'node': 'n38'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n99', 'n118', 'n145', 'n147'],
                'id': 'n200',
                'magnetic_type': 'III',
                'node': 'n48',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/C12v-C12#',
                'symbol': 'C_12v(C_12)',
                'unitary': {'member': 0, 'node': 'n34'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n100', 'n123', 'n136', 'n147'],
                'id': 'n201',
                'magnetic_type': 'III',
                'node': 'n48',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/C12v-C6v#',
                'symbol': 'C_12v(C_6v)',
                'unitary': {'member': 0, 'node': 'n39'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n101', 'n124', 'n136', 'n145'],
                'id': 'n202',
                'magnetic_type': 'III',
                'node': 'n48',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/C12v-C6v#',
                'symbol': 'C_12v(C_6v)',
                'unitary': {'member': 0, 'node': 'n40'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n102', 'n119', 'n141', 'n145', 'n149', 'n152'],
                'id': 'n203',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6h-D6#',
                'symbol': 'D_6h(D_6)',
                'unitary': {'member': 0, 'node': 'n35'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n103', 'n121', 'n137', 'n145', 'n150', 'n153'],
                'id': 'n204',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6h-C6h#',
                'symbol': 'D_6h(C_6h)',
                'unitary': {'member': 0, 'node': 'n37'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n104', 'n123', 'n137', 'n141', 'n151', 'n154'],
                'id': 'n205',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6h-C6v#',
                'symbol': 'D_6h(C_6v)',
                'unitary': {'member': 0, 'node': 'n39'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n105', 'n125', 'n138', 'n142', 'n146', 'n150', 'n152', 'n154'],
                'id': 'n206',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': False,
                'normalizer': 'n224',
                'order': 24,
                'record': 'magnetic/D6h-D3d#',
                'symbol': 'D_6h(D_3d)',
                'unitary': {'member': 0, 'node': 'n41'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n106', 'n126', 'n138', 'n143', 'n146', 'n149', 'n151', 'n153'],
                'id': 'n207',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': False,
                'normalizer': 'n224',
                'order': 24,
                'record': 'magnetic/D6h-D3h#',
                'symbol': 'D_6h(D_3h)',
                'unitary': {'member': 0, 'node': 'n42'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n107', 'n119', 'n144', 'n147'],
                'id': 'n208',
                'magnetic_type': 'III',
                'node': 'n50',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6d-D6#',
                'symbol': 'D_6d(D_6)',
                'unitary': {'member': 0, 'node': 'n35'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n108', 'n122', 'n137', 'n147'],
                'id': 'n209',
                'magnetic_type': 'III',
                'node': 'n50',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6d-S12#',
                'symbol': 'D_6d(S_12)',
                'unitary': {'member': 0, 'node': 'n38'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n109', 'n124', 'n137', 'n144'],
                'id': 'n210',
                'magnetic_type': 'III',
                'node': 'n50',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6d-C6v#',
                'symbol': 'D_6d(C_6v)',
                'unitary': {'member': 0, 'node': 'n40'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n110', 'n120', 'n141', 'n147', 'n155', 'n158'],
                'id': 'n211',
                'magnetic_type': 'III',
                'node': 'n51',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6h-D6#',
                'symbol': 'D_6h(D_6)',
                'unitary': {'member': 0, 'node': 'n36'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n111', 'n121', 'n139', 'n147', 'n156', 'n159'],
                'id': 'n212',
                'magnetic_type': 'III',
                'node': 'n51',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6h-C6h#',
                'symbol': 'D_6h(C_6h)',
                'unitary': {'member': 0, 'node': 'n37'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n112', 'n124', 'n139', 'n141', 'n157', 'n160'],
                'id': 'n213',
                'magnetic_type': 'III',
                'node': 'n51',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6h-C6v#',
                'symbol': 'D_6h(C_6v)',
                'unitary': {'member': 0, 'node': 'n40'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n113', 'n127', 'n140', 'n142', 'n148', 'n156', 'n158', 'n160'],
                'id': 'n214',
                'magnetic_type': 'III',
                'node': 'n51',
                'normal': False,
                'normalizer': 'n226',
                'order': 24,
                'record': 'magnetic/D6h-D3d#',
                'symbol': 'D_6h(D_3d)',
                'unitary': {'member': 0, 'node': 'n43'}
            },
            {
                'centralizer': 'n85',
                'class_size': 2,
                'covers': ['n114', 'n128', 'n140', 'n143', 'n148', 'n155', 'n157', 'n159'],
                'id': 'n215',
                'magnetic_type': 'III',
                'node': 'n51',
                'normal': False,
                'normalizer': 'n226',
                'order': 24,
                'record': 'magnetic/D6h-D3h#',
                'symbol': 'D_6h(D_3h)',
                'unitary': {'member': 0, 'node': 'n44'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n115', 'n120', 'n144', 'n145'],
                'id': 'n216',
                'magnetic_type': 'III',
                'node': 'n52',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6d-D6#',
                'symbol': 'D_6d(D_6)',
                'unitary': {'member': 0, 'node': 'n36'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n116', 'n122', 'n139', 'n145'],
                'id': 'n217',
                'magnetic_type': 'III',
                'node': 'n52',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6d-S12#',
                'symbol': 'D_6d(S_12)',
                'unitary': {'member': 0, 'node': 'n38'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n117', 'n123', 'n139', 'n144'],
                'id': 'n218',
                'magnetic_type': 'III',
                'node': 'n52',
                'normal': True,
                'normalizer': 'n235',
                'order': 24,
                'record': 'magnetic/D6d-C6v#',
                'symbol': 'D_6d(C_6v)',
                'unitary': {'member': 0, 'node': 'n39'}
            },
            {
                'centralizer': 'n85',
                'class_size': 3,
                'covers': [
                    'n161',
                    'n162',
                    'n163',
                    'n164',
                    'n165',
                    'n166',
                    'n167',
                    'n168',
                    'n169',
                    'n170',
                    'n171',
                    'n172',
                    'n173',
                    'n174',
                    'n175'
                ],
                'id': 'n219',
                'magnetic_type': 'II',
                'node': 'n45',
                'normal': False,
                'normalizer': 'n219',
                'order': 32,
                'record': 'magnetic/D4h-1p#',
                'symbol': "D_4h1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n161', 'n176', 'n177', 'n178', 'n179', 'n180', 'n181', 'n182'],
                'id': 'n220',
                'magnetic_type': 'I',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'rotation/D12h#',
                'symbol': 'D_12h'
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n162', 'n176', 'n183', 'n184', 'n185', 'n194', 'n195', 'n196'],
                'id': 'n221',
                'magnetic_type': 'II',
                'node': 'n46',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D12-1p#',
                'symbol': "D_121'"
            },
            {
                'centralizer': 'n222',
                'class_size': 1,
                'covers': ['n163', 'n177', 'n183', 'n186', 'n187', 'n197', 'n198', 'n199'],
                'id': 'n222',
                'magnetic_type': 'II',
                'node': 'n47',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/C12h-1p#',
                'symbol': "C_12h1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n164', 'n178', 'n183', 'n188', 'n189', 'n200', 'n201', 'n202'],
                'id': 'n223',
                'magnetic_type': 'II',
                'node': 'n48',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/C12v-1p#',
                'symbol': "C_12v1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n165', 'n179', 'n184', 'n186', 'n188', 'n190', 'n191', 'n203', 'n204', 'n205', 'n206', 'n207'],
                'id': 'n224',
                'magnetic_type': 'II',
                'node': 'n49',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D6h-1p#',
                'symbol': "D_6h1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n166', 'n180', 'n184', 'n187', 'n189', 'n208', 'n209', 'n210'],
                'id': 'n225',
                'magnetic_type': 'II',
                'node': 'n50',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D6d-1p#',
                'symbol': "D_6d1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n167', 'n181', 'n185', 'n186', 'n189', 'n192', 'n193', 'n211', 'n212', 'n213', 'n214', 'n215'],
                'id': 'n226',
                'magnetic_type': 'II',
                'node': 'n51',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D6h-1p#',
                'symbol': "D_6h1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n168', 'n182', 'n185', 'n187', 'n188', 'n216', 'n217', 'n218'],
                'id': 'n227',
                'magnetic_type': 'II',
                'node': 'n52',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D6d-1p#',
                'symbol': "D_6d1'"
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n169', 'n176', 'n197', 'n200', 'n203', 'n208', 'n211', 'n216'],
                'id': 'n228',
                'magnetic_type': 'III',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D12h-D12#',
                'symbol': 'D_12h(D_12)',
                'unitary': {'member': 0, 'node': 'n46'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n170', 'n177', 'n194', 'n200', 'n204', 'n209', 'n212', 'n217'],
                'id': 'n229',
                'magnetic_type': 'III',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D12h-C12h#',
                'symbol': 'D_12h(C_12h)',
                'unitary': {'member': 0, 'node': 'n47'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n171', 'n178', 'n194', 'n197', 'n205', 'n210', 'n213', 'n218'],
                'id': 'n230',
                'magnetic_type': 'III',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D12h-C12v#',
                'symbol': 'D_12h(C_12v)',
                'unitary': {'member': 0, 'node': 'n48'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n172', 'n179', 'n195', 'n198', 'n201', 'n208', 'n212', 'n218'],
                'id': 'n231',
                'magnetic_type': 'III',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D12h-D6h#',
                'symbol': 'D_12h(D_6h)',
                'unitary': {'member': 0, 'node': 'n49'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n173', 'n180', 'n195', 'n199', 'n202', 'n203', 'n213', 'n217'],
                'id': 'n232',
                'magnetic_type': 'III',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D12h-D6d#',
                'symbol': 'D_12h(D_6d)',
                'unitary': {'member': 0, 'node': 'n50'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n174', 'n181', 'n196', 'n198', 'n202', 'n204', 'n210', 'n216'],
                'id': 'n233',
                'magnetic_type': 'III',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D12h-D6h#',
                'symbol': 'D_12h(D_6h)',
                'unitary': {'member': 0, 'node': 'n51'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': ['n175', 'n182', 'n196', 'n199', 'n201', 'n205', 'n209', 'n211'],
                'id': 'n234',
                'magnetic_type': 'III',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n235',
                'order': 48,
                'record': 'magnetic/D12h-D6d#',
                'symbol': 'D_12h(D_6d)',
                'unitary': {'member': 0, 'node': 'n52'}
            },
            {
                'centralizer': 'n85',
                'class_size': 1,
                'covers': [
                    'n219',
                    'n220',
                    'n221',
                    'n222',
                    'n223',
                    'n224',
                    'n225',
                    'n226',
                    'n227',
                    'n228',
                    'n229',
                    'n230',
                    'n231',
                    'n232',
                    'n233',
                    'n234'
                ],
                'id': 'n235',
                'magnetic_type': 'II',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n235',
                'order': 96,
                'record': 'magnetic/D12h-1p#',
                'symbol': "D_12h1'"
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
                {'corepresentation': 'B1g', 'multiplicity': 1},
                {'corepresentation': 'B2g', 'multiplicity': 1},
                {'corepresentation': 'E2g', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E3g',
            'symmetrized_cube': [{'corepresentation': 'E3g', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'B1g', 'multiplicity': 1},
                {'corepresentation': 'B2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E4g',
            'symmetrized_cube': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E5g',
            'symmetrized_cube': [
                {'corepresentation': 'E3g', 'multiplicity': 1},
                {'corepresentation': 'E5g', 'multiplicity': 1}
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
                {'corepresentation': 'B1u', 'multiplicity': 1},
                {'corepresentation': 'B2u', 'multiplicity': 1},
                {'corepresentation': 'E2u', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E3u',
            'symmetrized_cube': [{'corepresentation': 'E3u', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'B1g', 'multiplicity': 1},
                {'corepresentation': 'B2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E4u',
            'symmetrized_cube': [
                {'corepresentation': 'A1u', 'multiplicity': 1},
                {'corepresentation': 'A2u', 'multiplicity': 1},
                {'corepresentation': 'E4u', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E4g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E5u',
            'symmetrized_cube': [
                {'corepresentation': 'E3u', 'multiplicity': 1},
                {'corepresentation': 'E5u', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E2g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/D12h#/character_table/irreps',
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 0, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
            'level': 'E3g',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1, 0, 0, 0, 0, 0, 2]}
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
            'level': 'E4g',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 0, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
            'level': 'E5g',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 0, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
            'level': 'E3u',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 0, 0, 0, 2]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1, 0, 0, 0, 0, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1, 0, 0, 0, 0, 0, 2]}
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
            'level': 'E4u',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 0, 0, 1, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
            'level': 'E5u',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]}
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
                'axial_even': {
                    'denominator': [2, 2, 12],
                    'numerator': [3, 2, 4, 3, 2, 1, 0, 0, 1, 2, 3, 4, 2, 3]
                },
                'axial_odd': {'denominator': [2, 2, 12], 'numerator': [3, 4, 4, 2, 2, 0, 0, 0, 1, 1, 3, 3, 2]},
                'polar_even': {'denominator': [2, 2, 12], 'numerator': [3, 0, 4, 0, 2, 0, 0, 0, 1, 0, 3, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 12], 'numerator': [3, 0, 4, 0, 2, 0, 0, 0, 1, 0, 3, 0, 2]}
            }
        }
    ]
}
