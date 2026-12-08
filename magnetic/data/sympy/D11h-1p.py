# D11h-1p (D_11h1'): data/json/D11h-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A1p', 'A2p', 'E1p', 'E2p', 'E3p', 'E4p', 'E5p', 'A1pp', 'A2pp', 'E1pp', 'E2pp', 'E3pp', 'E4pp', 'E5pp'],
        'kind': 'table',
        'products': [
            {
                'a': 'A1p',
                'b': 'A1p',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'A2p',
                'couplings': [
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E1p',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E2p',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E3p',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E4p',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E5p',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E1pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'A2p',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E1p',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E2p',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E3p',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E4p',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E5p',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E1pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E1p',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/27/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/27/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E2p',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/28/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3p',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/29/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E4p',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/30/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E5p',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/31/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E1pp',
                'couplings': [
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/34/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/34/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/35/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/36/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/37/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/38/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E2p',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/39/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/39/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/39/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E3p',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/40/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/40/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E4p',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/41/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/41/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E5p',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/42/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/42/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/43/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/44/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E1pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/45/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/45/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/46/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/46/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/46/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/47/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/47/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/48/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/48/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2p',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/49/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/49/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E3p',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/50/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/50/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/50/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E4p',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/51/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E5p',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/52/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/52/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/54/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E1pp',
                'couplings': [
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/55/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/55/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/56/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/57/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/57/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/57/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/58/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3p',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/59/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/59/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E4p',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/60/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/60/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/60/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E5p',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/61/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/62/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E1pp',
                'couplings': [
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/64/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/64/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/65/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/65/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/66/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/67/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/67/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/67/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4p',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/68/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E5p',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/69/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/69/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/69/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/70/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/71/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E1pp',
                'couplings': [
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/72/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/72/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/73/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/73/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/74/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/74/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/75/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/75/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5p',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/76/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/76/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/76/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'A1pp',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/77/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/78/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E1pp',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/79/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/80/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/82/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/83/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'A2pp',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/84/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E1pp',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/85/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/87/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/88/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/89/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E1pp',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/90/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/90/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/90/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/91/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/91/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/92/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/92/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/93/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/93/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/94/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/94/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E2pp',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/95/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/95/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/95/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/96/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/96/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/97/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/97/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/98/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/98/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E3pp',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/99/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/99/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/99/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/100/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E4p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/100/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/101/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/101/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E4pp',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/102/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/102/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/102/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/103/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/103/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E5pp',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/104/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/104/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D11h#/clebsch_gordan/products/104/couplings/2',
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
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                Rational(0,1),
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                Rational(0,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                Rational(0,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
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
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                Rational(0,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                Rational(0,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                Rational(0,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                Rational(0,1)
            ]
        ],
        'classes': [
            ['E'],
            ['C11'],
            ['C112'],
            ['C113'],
            ['C114'],
            ['C115'],
            ['C2'],
            ['sh'],
            ['S11'],
            ['S119'],
            ['S113'],
            ['S117'],
            ['S115'],
            ['sv']
        ],
        'rows': [
            ['A1p'],
            ['A2p'],
            ['E1p'],
            ['E2p'],
            ['E3p'],
            ['E4p'],
            ['E5p'],
            ['A1pp'],
            ['A2pp'],
            ['E1pp'],
            ['E2pp'],
            ['E3pp'],
            ['E4pp'],
            ['E5pp']
        ]
    },
    'corepresentations': [
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/0/couplings/0',
            'case': 'a',
            'irrep': 'A1p'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/14/couplings/0',
            'case': 'a',
            'irrep': 'A2p'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/27/couplings/0',
            'case': 'a',
            'irrep': 'E1p'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/39/couplings/0',
            'case': 'a',
            'irrep': 'E2p'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/50/couplings/0',
            'case': 'a',
            'irrep': 'E3p'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/60/couplings/0',
            'case': 'a',
            'irrep': 'E4p'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/69/couplings/0',
            'case': 'a',
            'irrep': 'E5p'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/77/couplings/0',
            'case': 'a',
            'irrep': 'A1pp'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/84/couplings/0',
            'case': 'a',
            'irrep': 'A2pp'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/90/couplings/0',
            'case': 'a',
            'irrep': 'E1pp'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/95/couplings/0',
            'case': 'a',
            'irrep': 'E2pp'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/99/couplings/0',
            'case': 'a',
            'irrep': 'E3pp'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/102/couplings/0',
            'case': 'a',
            'irrep': 'E4pp'
        },
        {
            'N': 'rotation/D11h#/clebsch_gordan/products/104/couplings/0',
            'case': 'a',
            'irrep': 'E5pp'
        }
    ],
    'fusion': {
        'corepresentations': ['A1p', 'A2p', 'E1p', 'E2p', 'E3p', 'E4p', 'E5p', 'A1pp', 'A2pp', 'E1pp', 'E2pp', 'E3pp', 'E4pp', 'E5pp'],
        'products': [
            {'a': 'A1p', 'b': 'A1p', 'terms': [{'corepresentation': 'A1p', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'A2p', 'terms': [{'corepresentation': 'A2p', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E1p', 'terms': [{'corepresentation': 'E1p', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E2p', 'terms': [{'corepresentation': 'E2p', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E3p', 'terms': [{'corepresentation': 'E3p', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E4p', 'terms': [{'corepresentation': 'E4p', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E5p', 'terms': [{'corepresentation': 'E5p', 'multiplicity': 1}]},
            {
                'a': 'A1p',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'A1pp', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'A2pp', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E1pp',
                'terms': [{'corepresentation': 'E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E2pp',
                'terms': [{'corepresentation': 'E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E3pp',
                'terms': [{'corepresentation': 'E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E4pp',
                'terms': [{'corepresentation': 'E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'A1p',
                'b': 'E5pp',
                'terms': [{'corepresentation': 'E5pp', 'multiplicity': 1}]
            },
            {'a': 'A2p', 'b': 'A2p', 'terms': [{'corepresentation': 'A1p', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E1p', 'terms': [{'corepresentation': 'E1p', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E2p', 'terms': [{'corepresentation': 'E2p', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E3p', 'terms': [{'corepresentation': 'E3p', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E4p', 'terms': [{'corepresentation': 'E4p', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E5p', 'terms': [{'corepresentation': 'E5p', 'multiplicity': 1}]},
            {
                'a': 'A2p',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'A2pp', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'A1pp', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E1pp',
                'terms': [{'corepresentation': 'E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E2pp',
                'terms': [{'corepresentation': 'E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E3pp',
                'terms': [{'corepresentation': 'E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E4pp',
                'terms': [{'corepresentation': 'E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'A2p',
                'b': 'E5pp',
                'terms': [{'corepresentation': 'E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1p',
                'b': 'E1p',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E2p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E2p',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E3p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3p',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E4p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E4p',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E5p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E5p',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E5p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1p',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'E1pp', 'multiplicity': 1}]
            },
            {
                'a': 'E1p',
                'b': 'E1pp',
                'terms': [
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E2pp',
                'terms': [
                    {'corepresentation': 'E1pp', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3pp',
                'terms': [
                    {'corepresentation': 'E2pp', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E4pp',
                'terms': [
                    {'corepresentation': 'E3pp', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E5pp',
                'terms': [
                    {'corepresentation': 'E4pp', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E2p',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E4p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E3p',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E5p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E4p',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E5p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E5p',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E4p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E2p',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'E2pp', 'multiplicity': 1}]
            },
            {
                'a': 'E2p',
                'b': 'E1pp',
                'terms': [
                    {'corepresentation': 'E1pp', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E2pp',
                'terms': [
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E3pp',
                'terms': [
                    {'corepresentation': 'E1pp', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E4pp',
                'terms': [
                    {'corepresentation': 'E2pp', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2p',
                'b': 'E5pp',
                'terms': [
                    {'corepresentation': 'E3pp', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E3p',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E5p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E4p',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E4p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E5p',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E3p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3p',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'E3pp', 'multiplicity': 1}]
            },
            {
                'a': 'E3p',
                'b': 'E1pp',
                'terms': [
                    {'corepresentation': 'E2pp', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E2pp',
                'terms': [
                    {'corepresentation': 'E1pp', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E3pp',
                'terms': [
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E4pp',
                'terms': [
                    {'corepresentation': 'E1pp', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3p',
                'b': 'E5pp',
                'terms': [
                    {'corepresentation': 'E2pp', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E4p',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E3p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E5p',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E2p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E4p',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'E4pp', 'multiplicity': 1}]
            },
            {
                'a': 'E4p',
                'b': 'E1pp',
                'terms': [
                    {'corepresentation': 'E3pp', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E2pp',
                'terms': [
                    {'corepresentation': 'E2pp', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E3pp',
                'terms': [
                    {'corepresentation': 'E1pp', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E4pp',
                'terms': [
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4p',
                'b': 'E5pp',
                'terms': [
                    {'corepresentation': 'E1pp', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E5p',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E1p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5p',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'E5pp', 'multiplicity': 1}]
            },
            {
                'a': 'E5p',
                'b': 'E1pp',
                'terms': [
                    {'corepresentation': 'E4pp', 'multiplicity': 1},
                    {'corepresentation': 'E5pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E2pp',
                'terms': [
                    {'corepresentation': 'E3pp', 'multiplicity': 1},
                    {'corepresentation': 'E4pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E3pp',
                'terms': [
                    {'corepresentation': 'E2pp', 'multiplicity': 1},
                    {'corepresentation': 'E3pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E4pp',
                'terms': [
                    {'corepresentation': 'E1pp', 'multiplicity': 1},
                    {'corepresentation': 'E2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5p',
                'b': 'E5pp',
                'terms': [
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'A1pp',
                'b': 'A1pp',
                'terms': [{'corepresentation': 'A1p', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'A2p', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E1pp',
                'terms': [{'corepresentation': 'E1p', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E2pp',
                'terms': [{'corepresentation': 'E2p', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E3pp',
                'terms': [{'corepresentation': 'E3p', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E4pp',
                'terms': [{'corepresentation': 'E4p', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E5pp',
                'terms': [{'corepresentation': 'E5p', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'A2pp',
                'terms': [{'corepresentation': 'A1p', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E1pp',
                'terms': [{'corepresentation': 'E1p', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E2pp',
                'terms': [{'corepresentation': 'E2p', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E3pp',
                'terms': [{'corepresentation': 'E3p', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E4pp',
                'terms': [{'corepresentation': 'E4p', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E5pp',
                'terms': [{'corepresentation': 'E5p', 'multiplicity': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E1pp',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E2p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E2pp',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E3p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E3pp',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E4p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E4pp',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E5p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E5pp',
                'terms': [
                    {'corepresentation': 'E4p', 'multiplicity': 1},
                    {'corepresentation': 'E5p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E2pp',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E4p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E3pp',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E5p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E4pp',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E5p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2pp',
                'b': 'E5pp',
                'terms': [
                    {'corepresentation': 'E3p', 'multiplicity': 1},
                    {'corepresentation': 'E4p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E3pp',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E5p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E4pp',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E4p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3pp',
                'b': 'E5pp',
                'terms': [
                    {'corepresentation': 'E2p', 'multiplicity': 1},
                    {'corepresentation': 'E3p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E4pp',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E3p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E4pp',
                'b': 'E5pp',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E2p', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5pp',
                'b': 'E5pp',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E1p', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/D11h#',
        'abstract_type': 'Z_2 x Z_2 x Dih(22)',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'D_11h x Z_2^T'}],
        'centralizer': {'normalizer_index': 22, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': [88, 11],
        'hermann_mauguin': "-22m21'",
        'images': {
            'axial_even': {'record': {'reason': 'outside-the-catalogue', 'value': None}, 'symbol': 'D_22'},
            'axial_odd': {'record': {'reason': 'outside-the-catalogue', 'value': None}, 'symbol': 'D_22h'},
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D11h#'
            },
            'polar_odd': {'record': {'reason': 'outside-the-catalogue', 'value': None}, 'symbol': 'D_22h'}
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "D_22h1'"},
        'preimage': 'magnetic-double/2D11h-1p#',
        'symbol': "D_11h1'",
        'symmetry_number': 'rotation/D11h#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D11h#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A1p',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A2p',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E1p',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '11,0'},
                            {'e': Rational(1,1), 'exponents': '0,11'}
                        ],
                        'degree': 11
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D11h#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D11h#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E2p',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '11,0'},
                            {'e': Rational(1,1), 'exponents': '0,11'}
                        ],
                        'degree': 11
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D11h#/subduction_unitary/levels/1/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D11h#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E3p',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '11,0'},
                            {'e': Rational(1,1), 'exponents': '0,11'}
                        ],
                        'degree': 11
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D11h#/subduction_unitary/levels/2/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D11h#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E4p',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '11,0'},
                            {'e': Rational(1,1), 'exponents': '0,11'}
                        ],
                        'degree': 11
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D11h#/subduction_unitary/levels/3/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D11h#/subduction_unitary/levels/3/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E5p',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '11,0'},
                            {'e': Rational(1,1), 'exponents': '0,11'}
                        ],
                        'degree': 11
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D11h#/subduction_unitary/levels/4/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D11h#/subduction_unitary/levels/4/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A1pp',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A2pp',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E1pp',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '22,0'},
                            {'e': Rational(1,1), 'exponents': '0,22'}
                        ],
                        'degree': 22
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D11h#/subduction_unitary/levels/5/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D11h#/subduction_unitary/levels/5/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E2pp',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '22,0'},
                            {'e': Rational(1,1), 'exponents': '0,22'}
                        ],
                        'degree': 22
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D11h#/subduction_unitary/levels/6/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D11h#/subduction_unitary/levels/6/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E3pp',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '22,0'},
                            {'e': Rational(1,1), 'exponents': '0,22'}
                        ],
                        'degree': 22
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D11h#/subduction_unitary/levels/7/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D11h#/subduction_unitary/levels/7/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E4pp',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '22,0'},
                            {'e': Rational(1,1), 'exponents': '0,22'}
                        ],
                        'degree': 22
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D11h#/subduction_unitary/levels/8/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D11h#/subduction_unitary/levels/8/symmetric/generating_function/numerators/0/coefficients'
                }
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E5pp',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '22,0'},
                            {'e': Rational(1,1), 'exponents': '0,22'}
                        ],
                        'degree': 22
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D11h#/subduction_unitary/levels/9/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D11h#/subduction_unitary/levels/9/symmetric/generating_function/numerators/0/coefficients'
                }
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D11h#/subduction_o3/parities/g/table/0/A1p'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D11h#/subduction_o3/parities/u/table/1/A1p'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D11h#/subduction_o3/parities/g/table/2/A1p'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D11h#/subduction_o3/parities/u/table/3/A1p'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D11h#/subduction_o3/parities/g/table/4/A1p'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D11h#/subduction_o3/parities/u/table/0/A1p'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D11h#/subduction_o3/parities/g/table/1/A1p'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D11h#/subduction_o3/parities/u/table/2/A1p'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D11h#/subduction_o3/parities/g/table/3/A1p'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D11h#/subduction_o3/parities/u/table/4/A1p'
            }
        ],
        'rings': {
            'axial_even': {'reason': 'outside-the-catalogue', 'value': None},
            'axial_odd': {'reason': 'outside-the-catalogue', 'value': None},
            'polar_even': 'rotation/D11h#/invariants',
            'polar_odd': {'reason': 'outside-the-catalogue', 'value': None}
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
                'rotation/D11h#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D11h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D11h#/invariants/vector_pairs/0/polynomials'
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
                    'rotation/D11h#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D11h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D11h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D11h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D11h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D11h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D11h#/invariants/vector_pairs/1/polynomials'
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
                    'rotation/D11h#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D11h#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D11h#/invariants/vector_pairs/2/polynomials'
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
                    'rotation/D11h#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D11h#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/D11h#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D11h-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1p',
                'operators': {'even': [{'corepresentation': 'A1p', 'multiplicity': 1}], 'odd': []},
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2p',
                'operators': {'even': [{'corepresentation': 'A1p', 'multiplicity': 1}], 'odd': []},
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1p',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'E2p', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2p', 'multiplicity': 1}]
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
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E2p',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'E4p', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2p', 'multiplicity': 1}]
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
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 1, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E3p',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'E5p', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2p', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 5, 'odd': 1},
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
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 1, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E4p',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'E3p', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2p', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 3, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E5p',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'E1p', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2p', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [1], 'electric-toroidal': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1pp',
                'operators': {'even': [{'corepresentation': 'A1p', 'multiplicity': 1}], 'odd': []},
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2pp',
                'operators': {'even': [{'corepresentation': 'A1p', 'multiplicity': 1}], 'odd': []},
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
                    'electric': {'denominator': [2, 11], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 1], 'numerator': []},
                    'magnetic-toroidal': {'denominator': [1, 1], 'numerator': []}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1pp',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'E2p', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2p', 'multiplicity': 1}]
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
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E2pp',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'E4p', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2p', 'multiplicity': 1}]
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
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 1, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E3pp',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'E5p', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2p', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 5, 'odd': 1},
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
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 1, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E4pp',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'E3p', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2p', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 3, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E5pp',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 1},
                        {'corepresentation': 'E1p', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2p', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [1], 'electric-toroidal': [2], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 2},
                        {'corepresentation': 'E2p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 1}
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
                    'electric': {'denominator': [2, 11], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 3},
                        {'corepresentation': 'E2p', 'multiplicity': 2},
                        {'corepresentation': 'E4p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 2},
                        {'corepresentation': 'E3pp', 'multiplicity': 1}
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
                    'electric': {'count': [3, 0, 7, 0, 9]},
                    'electric-toroidal': {'count': [0, 2, 0, 5, 0]},
                    'magnetic': {'count': [0, 4, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2, 11], 'numerator': [3, 0, 4, 0, 2, 0, 0, 1, 0, 3, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 11], 'numerator': [0, 2, 0, 3, 0, 1, 0, 0, 2, 0, 4, 0, 3]},
                    'magnetic': {'denominator': [2, 11], 'numerator': [0, 4, 0, 2, 0, 0, 0, 0, 1, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 11], 'numerator': [0, 0, 3, 0, 1, 0, 0, 0, 0, 2, 0, 4]}
                }
            }
        ]
    },
    'permutation_representations': 'rotation/D11h#/permutation_representations',
    'schema': 'point-group-atlas/magnetic/group/1',
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {
                'A1p': 1,
                'A1pp': 0,
                'A2p': 0,
                'A2pp': 0,
                'E1p': 0,
                'E1pp': 0,
                'E2p': 0,
                'E2pp': 0,
                'E3p': 0,
                'E3pp': 0,
                'E4p': 0,
                'E4pp': 0,
                'E5p': 0,
                'E5pp': 0
            },
            {
                'A1p': 0,
                'A1pp': 0,
                'A2p': 1,
                'A2pp': 0,
                'E1p': 0,
                'E1pp': 1,
                'E2p': 0,
                'E2pp': 0,
                'E3p': 0,
                'E3pp': 0,
                'E4p': 0,
                'E4pp': 0,
                'E5p': 0,
                'E5pp': 0
            },
            {
                'A1p': 1,
                'A1pp': 0,
                'A2p': 0,
                'A2pp': 0,
                'E1p': 0,
                'E1pp': 1,
                'E2p': 1,
                'E2pp': 0,
                'E3p': 0,
                'E3pp': 0,
                'E4p': 0,
                'E4pp': 0,
                'E5p': 0,
                'E5pp': 0
            },
            {
                'A1p': 0,
                'A1pp': 0,
                'A2p': 1,
                'A2pp': 0,
                'E1p': 0,
                'E1pp': 1,
                'E2p': 1,
                'E2pp': 0,
                'E3p': 0,
                'E3pp': 1,
                'E4p': 0,
                'E4pp': 0,
                'E5p': 0,
                'E5pp': 0
            },
            {
                'A1p': 1,
                'A1pp': 0,
                'A2p': 0,
                'A2pp': 0,
                'E1p': 0,
                'E1pp': 1,
                'E2p': 1,
                'E2pp': 0,
                'E3p': 0,
                'E3pp': 1,
                'E4p': 1,
                'E4pp': 0,
                'E5p': 0,
                'E5pp': 0
            },
            {
                'A1p': 0,
                'A1pp': 0,
                'A2p': 1,
                'A2pp': 0,
                'E1p': 0,
                'E1pp': 1,
                'E2p': 1,
                'E2pp': 0,
                'E3p': 0,
                'E3pp': 1,
                'E4p': 1,
                'E4pp': 0,
                'E5p': 0,
                'E5pp': 1
            },
            {
                'A1p': 1,
                'A1pp': 0,
                'A2p': 0,
                'A2pp': 0,
                'E1p': 0,
                'E1pp': 1,
                'E2p': 1,
                'E2pp': 0,
                'E3p': 0,
                'E3pp': 1,
                'E4p': 1,
                'E4pp': 0,
                'E5p': 1,
                'E5pp': 1
            }
        ],
        'u': [
            {
                'A1p': 0,
                'A1pp': 1,
                'A2p': 0,
                'A2pp': 0,
                'E1p': 0,
                'E1pp': 0,
                'E2p': 0,
                'E2pp': 0,
                'E3p': 0,
                'E3pp': 0,
                'E4p': 0,
                'E4pp': 0,
                'E5p': 0,
                'E5pp': 0
            },
            {
                'A1p': 0,
                'A1pp': 0,
                'A2p': 0,
                'A2pp': 1,
                'E1p': 1,
                'E1pp': 0,
                'E2p': 0,
                'E2pp': 0,
                'E3p': 0,
                'E3pp': 0,
                'E4p': 0,
                'E4pp': 0,
                'E5p': 0,
                'E5pp': 0
            },
            {
                'A1p': 0,
                'A1pp': 1,
                'A2p': 0,
                'A2pp': 0,
                'E1p': 1,
                'E1pp': 0,
                'E2p': 0,
                'E2pp': 1,
                'E3p': 0,
                'E3pp': 0,
                'E4p': 0,
                'E4pp': 0,
                'E5p': 0,
                'E5pp': 0
            },
            {
                'A1p': 0,
                'A1pp': 0,
                'A2p': 0,
                'A2pp': 1,
                'E1p': 1,
                'E1pp': 0,
                'E2p': 0,
                'E2pp': 1,
                'E3p': 1,
                'E3pp': 0,
                'E4p': 0,
                'E4pp': 0,
                'E5p': 0,
                'E5pp': 0
            },
            {
                'A1p': 0,
                'A1pp': 1,
                'A2p': 0,
                'A2pp': 0,
                'E1p': 1,
                'E1pp': 0,
                'E2p': 0,
                'E2pp': 1,
                'E3p': 1,
                'E3pp': 0,
                'E4p': 0,
                'E4pp': 1,
                'E5p': 0,
                'E5pp': 0
            },
            {
                'A1p': 0,
                'A1pp': 0,
                'A2p': 0,
                'A2pp': 1,
                'E1p': 1,
                'E1pp': 0,
                'E2p': 0,
                'E2pp': 1,
                'E3p': 1,
                'E3pp': 0,
                'E4p': 0,
                'E4pp': 1,
                'E5p': 1,
                'E5pp': 0
            },
            {
                'A1p': 0,
                'A1pp': 1,
                'A2p': 0,
                'A2pp': 0,
                'E1p': 1,
                'E1pp': 0,
                'E2p': 0,
                'E2pp': 1,
                'E3p': 1,
                'E3pp': 0,
                'E4p': 0,
                'E4pp': 1,
                'E5p': 1,
                'E5pp': 1
            }
        ]
    },
    'subduction_o3': 'rotation/D11h#/subduction_o3',
    'subgroup_lattice': {
        'nodes': [
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n31',
                'order': 1,
                'record': 'rotation/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n00'],
                'id': 'n01',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n15',
                'order': 2,
                'record': 'rotation/C2#',
                'symbol': 'C_2'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n31',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n00'],
                'id': 'n03',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n15',
                'order': 2,
                'record': 'rotation/C1v#',
                'symbol': 'C_1v'
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'magnetic_type': 'II',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n31',
                'order': 2,
                'record': 'magnetic/C1-1p#',
                'symbol': "C_11'"
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n00'],
                'id': 'n05',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n06',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n31',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n00'],
                'id': 'n07',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n15',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n08',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n15',
                'order': 4,
                'record': 'rotation/C2v#',
                'symbol': 'C_2v'
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n09',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C2-1p#',
                'symbol': "C_21'"
            },
            {
                'centralizer': 'n31',
                'class_size': 1,
                'covers': ['n02', 'n04', 'n06'],
                'id': 'n10',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n31',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n11',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n01', 'n06', 'n07'],
                'id': 'n12',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n02', 'n05', 'n07'],
                'id': 'n13',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n03', 'n05', 'n06'],
                'id': 'n14',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'centralizer': 'n15',
                'class_size': 11,
                'covers': ['n08', 'n09', 'n10', 'n11', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n15',
                'order': 8,
                'record': 'magnetic/C2v-1p#',
                'symbol': "C_2v1'"
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n16',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n31',
                'order': 11,
                'record': 'rotation/C11#',
                'symbol': 'C_11'
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n01', 'n16'],
                'id': 'n17',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n31',
                'order': 22,
                'record': 'rotation/D11#',
                'symbol': 'D_11'
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n02', 'n16'],
                'id': 'n18',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n31',
                'order': 22,
                'record': 'rotation/C11h#',
                'symbol': 'C_11h'
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n03', 'n16'],
                'id': 'n19',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n31',
                'order': 22,
                'record': 'rotation/C11v#',
                'symbol': 'C_11v'
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n04', 'n16'],
                'id': 'n20',
                'magnetic_type': 'II',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n31',
                'order': 22,
                'record': 'magnetic/C11-1p#',
                'symbol': "C_111'"
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n05', 'n16'],
                'id': 'n21',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n31',
                'order': 22,
                'record': 'magnetic/D11-C11#',
                'symbol': 'D_11(C_11)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n06', 'n16'],
                'id': 'n22',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n31',
                'order': 22,
                'record': 'magnetic/C11h-C11#',
                'symbol': 'C_11h(C_11)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n07', 'n16'],
                'id': 'n23',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n31',
                'order': 22,
                'record': 'magnetic/C11v-C11#',
                'symbol': 'C_11v(C_11)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n08', 'n17', 'n18', 'n19'],
                'id': 'n24',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 44,
                'record': 'rotation/D11h#',
                'symbol': 'D_11h'
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n09', 'n17', 'n20', 'n21'],
                'id': 'n25',
                'magnetic_type': 'II',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n31',
                'order': 44,
                'record': 'magnetic/D11-1p#',
                'symbol': "D_111'"
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n10', 'n18', 'n20', 'n22'],
                'id': 'n26',
                'magnetic_type': 'II',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n31',
                'order': 44,
                'record': 'magnetic/C11h-1p#',
                'symbol': "C_11h1'"
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n11', 'n19', 'n20', 'n23'],
                'id': 'n27',
                'magnetic_type': 'II',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n31',
                'order': 44,
                'record': 'magnetic/C11v-1p#',
                'symbol': "C_11v1'"
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n12', 'n17', 'n22', 'n23'],
                'id': 'n28',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 44,
                'record': 'magnetic/D11h-D11#',
                'symbol': 'D_11h(D_11)',
                'unitary': {'member': 0, 'node': 'n06'}
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n13', 'n18', 'n21', 'n23'],
                'id': 'n29',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 44,
                'record': 'magnetic/D11h-C11h#',
                'symbol': 'D_11h(C_11h)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n14', 'n19', 'n21', 'n22'],
                'id': 'n30',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 44,
                'record': 'magnetic/D11h-C11v#',
                'symbol': 'D_11h(C_11v)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n15', 'n24', 'n25', 'n26', 'n27', 'n28', 'n29', 'n30'],
                'id': 'n31',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 88,
                'record': 'magnetic/D11h-1p#',
                'symbol': "D_11h1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1p',
            'symmetrized_cube': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2p',
            'symmetrized_cube': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'corepresentation': 'E1p',
            'symmetrized_cube': [
                {'corepresentation': 'E1p', 'multiplicity': 1},
                {'corepresentation': 'E3p', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1p', 'multiplicity': 1},
                {'corepresentation': 'E2p', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'corepresentation': 'E2p',
            'symmetrized_cube': [
                {'corepresentation': 'E2p', 'multiplicity': 1},
                {'corepresentation': 'E5p', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1p', 'multiplicity': 1},
                {'corepresentation': 'E4p', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'corepresentation': 'E3p',
            'symmetrized_cube': [
                {'corepresentation': 'E2p', 'multiplicity': 1},
                {'corepresentation': 'E3p', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1p', 'multiplicity': 1},
                {'corepresentation': 'E5p', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'corepresentation': 'E4p',
            'symmetrized_cube': [
                {'corepresentation': 'E1p', 'multiplicity': 1},
                {'corepresentation': 'E4p', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1p', 'multiplicity': 1},
                {'corepresentation': 'E3p', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'corepresentation': 'E5p',
            'symmetrized_cube': [
                {'corepresentation': 'E4p', 'multiplicity': 1},
                {'corepresentation': 'E5p', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1p', 'multiplicity': 1},
                {'corepresentation': 'E1p', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1pp',
            'symmetrized_cube': [{'corepresentation': 'A1pp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2pp',
            'symmetrized_cube': [{'corepresentation': 'A2pp', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'corepresentation': 'E1pp',
            'symmetrized_cube': [
                {'corepresentation': 'E1pp', 'multiplicity': 1},
                {'corepresentation': 'E3pp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1p', 'multiplicity': 1},
                {'corepresentation': 'E2p', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'corepresentation': 'E2pp',
            'symmetrized_cube': [
                {'corepresentation': 'E2pp', 'multiplicity': 1},
                {'corepresentation': 'E5pp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1p', 'multiplicity': 1},
                {'corepresentation': 'E4p', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'corepresentation': 'E3pp',
            'symmetrized_cube': [
                {'corepresentation': 'E2pp', 'multiplicity': 1},
                {'corepresentation': 'E3pp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1p', 'multiplicity': 1},
                {'corepresentation': 'E5p', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'corepresentation': 'E4pp',
            'symmetrized_cube': [
                {'corepresentation': 'E1pp', 'multiplicity': 1},
                {'corepresentation': 'E4pp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1p', 'multiplicity': 1},
                {'corepresentation': 'E3p', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2p', 'multiplicity': 1}],
            'corepresentation': 'E5pp',
            'symmetrized_cube': [
                {'corepresentation': 'E4pp', 'multiplicity': 1},
                {'corepresentation': 'E5pp', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1p', 'multiplicity': 1},
                {'corepresentation': 'E1p', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/D11h#/character_table/irreps',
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
            'level': 'A1p',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 22], 'numerator': [1]}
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
            'level': 'A2p',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 22], 'numerator': [1]}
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
            'level': 'E1p',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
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
            'level': 'E2p',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 1, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1]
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
            'level': 'E3p',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 1, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E4p',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 4, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 5, '2,1': 3, '2,2': 6, '3,1': 5},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 4, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5p',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 22], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 22], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1]}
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
            'level': 'A1pp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 22], 'numerator': [1]}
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
            'level': 'A2pp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 22], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 22], 'numerator': [1]}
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
            'level': 'E1pp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                }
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
            'level': 'E2pp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 1, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1]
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
            'level': 'E3pp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 1, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 2, '2,1': 3, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E4pp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1]
                }
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 4, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 3, '1,3': 4, '2,1': 3, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 5, '2,1': 3, '2,2': 6, '3,1': 5},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 4, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5pp',
            'series': {
                'axial_even': {
                    'denominator': [2, 2, 22],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'axial_odd': {'denominator': [2, 2, 22], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 22], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1]}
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
                    'denominator': [2, 2, 22],
                    'numerator': [2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]
                }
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
                    'denominator': [2, 2, 22],
                    'numerator': [3, 2, 4, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 2, 3]
                },
                'axial_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [3, 4, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 2]
                },
                'polar_even': {'denominator': [2, 2, 11], 'numerator': [3, 0, 4, 0, 2, 0, 0, 1, 0, 3, 0, 2]},
                'polar_odd': {
                    'denominator': [2, 2, 22],
                    'numerator': [3, 0, 4, 0, 2, 0, 0, 0, 0, 2, 0, 4, 0, 3, 0, 1, 0, 0, 1, 0, 3, 0, 2]
                }
            }
        }
    ]
}
