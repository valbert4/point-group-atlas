# 2Dinfh-Cinfh (2D_infh(C_infh)): data/json/2Dinfh-Cinfh.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_components': [
        {
            'component': 'c2p',
            'inverse': {'component': 'c2p', 'same': True},
            'square': {'component': 'Cphi', 'turn': [0, 1]}
        },
        {
            'component': 'sv',
            'inverse': {'component': 'sv', 'same': True},
            'square': {'component': 'Cphi', 'turn': [0, 1]}
        }
    ],
    'class_space': 'double/2Cinfh#/character_functions/class_space',
    'clebsch_gordan': {
        'corepresentations': ['Ag', '1Eg', '2Eg', 'Au', '1Eu', '2Eu', '1Ehg', '2Ehg', '1Ehu', '2Ehu'],
        'group': '2D_infh(C_infh)',
        'kind': 'family-law',
        'products': [
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehg', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehu', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehu', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehg', 'index': 'n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Ehg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Ehg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ag'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Au'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eu', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Au'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eu', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eu', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm > n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '1Eg', 'index': 'm-n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm == n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': 'Ag'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm < n',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eg', 'index': 'n-m'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': {'corepresentation': '2Ehu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': {'corepresentation': '2Eg', 'index': 'm+n'},
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            }
        ],
        'rules': [
            "e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of volume I's section 9 for a vector family, the kets of volume II's section 26.1 for a spinor family of its section 29.2, or the two irreps of a pair), the kinds of the factors named after the product (a vector and a spinor factor, or two spinor factors); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)",
            'every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in 2H and (U1 (x) U2) C = C* U for the representative, U = N in case (a); its rows and coefficients are the same at every index pair of its condition',
            'the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)',
            'A_g (x) 1E_n,g, a vector and a spinor factor: 1E_n,g |1> = e1 f1',
            'A_g (x) 2E_n,g, a vector and a spinor factor: 2E_n,g |1> = e1 f1',
            'A_g (x) 1E_n,u, a vector and a spinor factor: 1E_n,u |1> = e1 f1',
            'A_g (x) 2E_n,u, a vector and a spinor factor: 2E_n,u |1> = e1 f1',
            '1E_mg (x) 1E_n,g, a vector and a spinor factor: 1E_(m+n),g |1> = e1 f1',
            '1E_mg (x) 2E_n,g, a vector and a spinor factor, m > n: 1E_(m-n),g |1> = e1 f1',
            '1E_mg (x) 2E_n,g, a vector and a spinor factor, m < n: 2E_(n-m),g |1> = e1 f1',
            '1E_mg (x) 1E_n,u, a vector and a spinor factor: 1E_(m+n),u |1> = e1 f1',
            '1E_mg (x) 2E_n,u, a vector and a spinor factor, m > n: 1E_(m-n),u |1> = e1 f1',
            '1E_mg (x) 2E_n,u, a vector and a spinor factor, m < n: 2E_(n-m),u |1> = e1 f1',
            '2E_mg (x) 1E_n,g, a vector and a spinor factor, m > n: 2E_(m-n),g |1> = e1 f1',
            '2E_mg (x) 1E_n,g, a vector and a spinor factor, m < n: 1E_(n-m),g |1> = e1 f1',
            '2E_mg (x) 2E_n,g, a vector and a spinor factor: 2E_(m+n),g |1> = e1 f1',
            '2E_mg (x) 1E_n,u, a vector and a spinor factor, m > n: 2E_(m-n),u |1> = e1 f1',
            '2E_mg (x) 1E_n,u, a vector and a spinor factor, m < n: 1E_(n-m),u |1> = e1 f1',
            '2E_mg (x) 2E_n,u, a vector and a spinor factor: 2E_(m+n),u |1> = e1 f1',
            'A_u (x) 1E_n,g, a vector and a spinor factor: 1E_n,u |1> = e1 f1',
            'A_u (x) 2E_n,g, a vector and a spinor factor: 2E_n,u |1> = e1 f1',
            'A_u (x) 1E_n,u, a vector and a spinor factor: 1E_n,g |1> = e1 f1',
            'A_u (x) 2E_n,u, a vector and a spinor factor: 2E_n,g |1> = e1 f1',
            '1E_mu (x) 1E_n,g, a vector and a spinor factor: 1E_(m+n),u |1> = e1 f1',
            '1E_mu (x) 2E_n,g, a vector and a spinor factor, m > n: 1E_(m-n),u |1> = e1 f1',
            '1E_mu (x) 2E_n,g, a vector and a spinor factor, m < n: 2E_(n-m),u |1> = e1 f1',
            '1E_mu (x) 1E_n,u, a vector and a spinor factor: 1E_(m+n),g |1> = e1 f1',
            '1E_mu (x) 2E_n,u, a vector and a spinor factor, m > n: 1E_(m-n),g |1> = e1 f1',
            '1E_mu (x) 2E_n,u, a vector and a spinor factor, m < n: 2E_(n-m),g |1> = e1 f1',
            '2E_mu (x) 1E_n,g, a vector and a spinor factor, m > n: 2E_(m-n),u |1> = e1 f1',
            '2E_mu (x) 1E_n,g, a vector and a spinor factor, m < n: 1E_(n-m),u |1> = e1 f1',
            '2E_mu (x) 2E_n,g, a vector and a spinor factor: 2E_(m+n),u |1> = e1 f1',
            '2E_mu (x) 1E_n,u, a vector and a spinor factor, m > n: 2E_(m-n),g |1> = e1 f1',
            '2E_mu (x) 1E_n,u, a vector and a spinor factor, m < n: 1E_(n-m),g |1> = e1 f1',
            '2E_mu (x) 2E_n,u, a vector and a spinor factor: 2E_(m+n),g |1> = e1 f1',
            '1E_m,g (x) 1E_n,g, two spinor factors: 1E_(m+n)g |1> = e1 f1',
            '1E_m,g (x) 2E_n,g, two spinor factors, m > n: 1E_(m-n)g |1> = e1 f1',
            '1E_m,g (x) 2E_n,g, two spinor factors, m == n: A_g |1> = e1 f1',
            '1E_m,g (x) 2E_n,g, two spinor factors, m < n: 2E_(n-m)g |1> = e1 f1',
            '1E_m,g (x) 1E_n,u, two spinor factors: 1E_(m+n)u |1> = e1 f1',
            '1E_m,g (x) 2E_n,u, two spinor factors, m > n: 1E_(m-n)u |1> = e1 f1',
            '1E_m,g (x) 2E_n,u, two spinor factors, m == n: A_u |1> = e1 f1',
            '1E_m,g (x) 2E_n,u, two spinor factors, m < n: 2E_(n-m)u |1> = e1 f1',
            '2E_m,g (x) 2E_n,g, two spinor factors: 2E_(m+n)g |1> = e1 f1',
            '2E_m,g (x) 1E_n,u, two spinor factors, m > n: 2E_(m-n)u |1> = e1 f1',
            '2E_m,g (x) 1E_n,u, two spinor factors, m == n: A_u |1> = e1 f1',
            '2E_m,g (x) 1E_n,u, two spinor factors, m < n: 1E_(n-m)u |1> = e1 f1',
            '2E_m,g (x) 2E_n,u, two spinor factors: 2E_(m+n)u |1> = e1 f1',
            '1E_m,u (x) 1E_n,u, two spinor factors: 1E_(m+n)g |1> = e1 f1',
            '1E_m,u (x) 2E_n,u, two spinor factors, m > n: 1E_(m-n)g |1> = e1 f1',
            '1E_m,u (x) 2E_n,u, two spinor factors, m == n: A_g |1> = e1 f1',
            '1E_m,u (x) 2E_n,u, two spinor factors, m < n: 2E_(n-m)g |1> = e1 f1',
            '2E_m,u (x) 2E_n,u, two spinor factors: 2E_(m+n)g |1> = e1 f1'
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
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'psi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'psi'
                }
            },
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'psi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'psi'
                }
            },
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'psi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'psi'
                }
            },
            {
                'Cphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(1,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'psi'
                },
                'iCphi': {
                    'f': 'trig',
                    'terms': [
                        {
                            'cos': Rational(-1,1),
                            'harmonic': {'coefficient': 2, 'constant': 0, 'index_symbol': 'n'},
                            'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                        }
                    ],
                    'var': 'psi'
                }
            }
        ],
        'classes': [
            {'component': 'Cphi', 't0': [0, 1], 't1': [2, 1]},
            {'component': 'iCphi', 't0': [0, 1], 't1': [2, 1]}
        ],
        'rows': [['1Ehg'], ['2Ehg'], ['1Ehu'], ['2Ehu']]
    },
    'corepresentations': [
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': '1Ehg',
            'index': 'n',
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
                                }
                            ],
                            'var': 'psi'
                        },
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(1,1),
                                    'harmonic': {'coefficient': 0, 'constant': 0},
                                    'sin': Rational(0,1)
                                }
                            ],
                            'var': 'psi'
                        },
                        'component': 'sv',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': '2Ehg',
            'index': 'n',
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
                                }
                            ],
                            'var': 'psi'
                        },
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(1,1),
                                    'harmonic': {'coefficient': 0, 'constant': 0},
                                    'sin': Rational(0,1)
                                }
                            ],
                            'var': 'psi'
                        },
                        'component': 'sv',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': '1Ehu',
            'index': 'n',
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
                                }
                            ],
                            'var': 'psi'
                        },
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(1,1),
                                    'harmonic': {'coefficient': 0, 'constant': 0},
                                    'sin': Rational(0,1)
                                }
                            ],
                            'var': 'psi'
                        },
                        'component': 'sv',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        },
        {
            'N': {'diag': ['1'], 'form': 'diagonal'},
            'case': 'a',
            'family': '2Ehu',
            'index': 'n',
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
                                }
                            ],
                            'var': 'psi'
                        },
                        'component': 'c2p',
                        'mass': [1, 2]
                    },
                    {
                        'chi': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(1,1),
                                    'harmonic': {'coefficient': 0, 'constant': 0},
                                    'sin': Rational(0,1)
                                }
                            ],
                            'var': 'psi'
                        },
                        'component': 'sv',
                        'mass': [1, 2]
                    }
                ],
                'value': 1
            }
        }
    ],
    'domain': 'continuous',
    'frame': 'magnetic/Dinfh-Cinfh#/frame',
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'corepresentations': ['Ag', '1Eg', '2Eg', 'Au', '1Eu', '2Eu', '1Ehg', '2Ehg', '1Ehu', '2Ehu'],
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Ehg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Ag'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Ehu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehg', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Ehg', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Ehg', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehu', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Ehu', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Ehu', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '2Ehg', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '1Ehg', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Ehg', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '2Ehu', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '1Ehu', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Ehu', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Ehu', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': 'Au'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Ehg', 'index': 'n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehu', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Ehu', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Ehu', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Ehg', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Ehg', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Ehg', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '2Ehu', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '1Ehu', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Ehu', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '2Ehg', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '1Ehg', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Eu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Ehg', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eg', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Eg', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm == n',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Eg', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eu', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Eu', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Eu', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehg', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eg', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '2Eu', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Ehg', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '1Eu', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Ehg', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eu', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '1Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '1Eg', 'index': 'm+n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm > n',
                'terms': [{'corepresentation': '1Eg', 'index': 'm-n', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm == n',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '1Ehu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'm < n',
                'terms': [{'corepresentation': '2Eg', 'index': 'n-m', 'multiplicity': 1}]
            },
            {
                'a': {'corepresentation': '2Ehu', 'index': 'm'},
                'b': {'corepresentation': '2Ehu', 'index': 'n'},
                'condition': 'always',
                'terms': [{'corepresentation': '2Eg', 'index': 'm+n', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2Dinfh#',
        'H': 'double/2Cinfh#',
        'abstract_type': 'rotation/Dinfh#/group/abstract_type',
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': "2C_i1'"
        },
        'cover_of': 'magnetic/Dinfh-Cinfh#',
        'gap_smallgroup_id': 'double/2Dinfh#/group/gap_smallgroup_id',
        'hermann_mauguin': "^dinf/mm'",
        'magnetic_type': 'III',
        'normalizer': {'index': 2, 'symbol': "2D_infh1'"},
        'subgroup': 'double/2Dinfh#/subduction_subgroups/continuous/1',
        'symbol': '2D_infh(C_infh)'
    },
    'level_operators': [],
    'representative': {'component': 'c2p', 'turn': [0, 1]},
    'schema': 'point-group-atlas/magnetic-double/group-continuous/1',
    'signs': [
        {'component': 'Cphi', 'sign': 1},
        {'component': 'c2p', 'sign': -1},
        {'component': 'iCphi', 'sign': 1},
        {'component': 'sv', 'sign': -1}
    ],
    'splitting': [
        {
            'index': 'n',
            'irrep': 'Ehg',
            'terms': [
                {'corepresentation': '1Ehg', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': 'n', 'multiplicity': 1}
            ]
        },
        {
            'index': 'n',
            'irrep': 'Ehu',
            'terms': [
                {'corepresentation': '1Ehu', 'index': 'n', 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': 'n', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_corepresentations': {
        'g': [
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(1,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '1Ehg', 'index': Rational(13,2), 'multiplicity': 1},
                {'corepresentation': '2Ehg', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ],
        'rule': 'D^(J,p) | 2D_infh(C_infh) = sum_{n=1/2..J} (1E_n,x + 2E_n,x),  x = g if p=+1 else u',
        'twoJ_max': 13,
        'u': [
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(1,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(3,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(5,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(7,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(9,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(11,2), 'multiplicity': 1}
            ],
            [
                {'corepresentation': '1Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(1,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(3,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(5,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(7,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(9,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(11,2), 'multiplicity': 1},
                {'corepresentation': '1Ehu', 'index': Rational(13,2), 'multiplicity': 1},
                {'corepresentation': '2Ehu', 'index': Rational(13,2), 'multiplicity': 1}
            ]
        ]
    },
    'subgroup_classes': {
        'classes': 'magnetic/Dinfh-Cinfh#/subgroup_classes',
        'continuous': [
            {'preimage': 'double/2Cinf#', 'sections': []},
            {'preimage': 'double/2Cinfh#', 'sections': []},
            {'preimage': 'magnetic-double/2Cinfv-Cinf#', 'sections': []},
            {'preimage': 'magnetic-double/2Dinf-Cinf#', 'sections': []}
        ],
        'finite': [
            {'preimage': 'double/2C1#', 'sections': ['double/C1#']},
            {'preimage': 'double/2C2#', 'sections': []},
            {'preimage': 'double/2C3#', 'sections': ['double/C3#']},
            {'preimage': 'double/2C4#', 'sections': []},
            {'preimage': 'double/2C5#', 'sections': ['double/C5#']},
            {'preimage': 'double/2C6#', 'sections': []},
            {'preimage': 'double/2C7#', 'sections': ['double/C7#']},
            {'preimage': 'double/2C8#', 'sections': []},
            {'preimage': 'double/2C9#', 'sections': ['double/C9#']},
            {'preimage': 'double/2C10#', 'sections': []},
            {'preimage': 'double/2C11#', 'sections': ['double/C11#']},
            {'preimage': 'double/2C12#', 'sections': []},
            {'preimage': 'double/2S2#', 'sections': ['double/S2#', 'double/S2b#']},
            {'preimage': 'double/2S4#', 'sections': []},
            {'preimage': 'double/2S6#', 'sections': ['double/S6#', 'double/S6b#']},
            {'preimage': 'double/2S8#', 'sections': []},
            {'preimage': 'double/2S10#', 'sections': ['double/S10#', 'double/S10b#']},
            {'preimage': 'double/2S12#', 'sections': []},
            {'preimage': 'double/2S14#', 'sections': ['double/S14#', 'double/S14b#']},
            {'preimage': 'double/2S16#', 'sections': []},
            {'preimage': 'double/2S18#', 'sections': ['double/S18#', 'double/S18b#']},
            {'preimage': 'double/2S20#', 'sections': []},
            {'preimage': 'double/2S22#', 'sections': ['double/S22#', 'double/S22b#']},
            {'preimage': 'double/2S24#', 'sections': []},
            {'preimage': 'double/2C1h#', 'sections': []},
            {'preimage': 'double/2C2h#', 'sections': []},
            {'preimage': 'double/2C3h#', 'sections': []},
            {'preimage': 'double/2C4h#', 'sections': []},
            {'preimage': 'double/2C5h#', 'sections': []},
            {'preimage': 'double/2C6h#', 'sections': []},
            {'preimage': 'double/2C7h#', 'sections': []},
            {'preimage': 'double/2C8h#', 'sections': []},
            {'preimage': 'double/2C9h#', 'sections': []},
            {'preimage': 'double/2C10h#', 'sections': []},
            {'preimage': 'double/2C11h#', 'sections': []},
            {'preimage': 'double/2C12h#', 'sections': []},
            {'preimage': 'magnetic-double/2C1v-C1#', 'sections': ['magnetic-double/C1v-C1#']},
            {'preimage': 'magnetic-double/2C2v-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2C3v-C3#', 'sections': ['magnetic-double/C3v-C3#']},
            {'preimage': 'magnetic-double/2C4v-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2C5v-C5#', 'sections': ['magnetic-double/C5v-C5#']},
            {'preimage': 'magnetic-double/2C6v-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2C7v-C7#', 'sections': ['magnetic-double/C7v-C7#']},
            {'preimage': 'magnetic-double/2C8v-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2C9v-C9#', 'sections': ['magnetic-double/C9v-C9#']},
            {'preimage': 'magnetic-double/2C10v-C10#', 'sections': []},
            {
                'preimage': 'magnetic-double/2C11v-C11#',
                'sections': ['magnetic-double/C11v-C11#']
            },
            {'preimage': 'magnetic-double/2C12v-C12#', 'sections': []},
            {'preimage': 'magnetic-double/2D1-C1#', 'sections': ['magnetic-double/D1-C1#']},
            {'preimage': 'magnetic-double/2D2-C2#', 'sections': []},
            {'preimage': 'magnetic-double/2D3-C3#', 'sections': ['magnetic-double/D3-C3#']},
            {'preimage': 'magnetic-double/2D4-C4#', 'sections': []},
            {'preimage': 'magnetic-double/2D5-C5#', 'sections': ['magnetic-double/D5-C5#']},
            {'preimage': 'magnetic-double/2D6-C6#', 'sections': []},
            {'preimage': 'magnetic-double/2D7-C7#', 'sections': ['magnetic-double/D7-C7#']},
            {'preimage': 'magnetic-double/2D8-C8#', 'sections': []},
            {'preimage': 'magnetic-double/2D9-C9#', 'sections': ['magnetic-double/D9-C9#']},
            {'preimage': 'magnetic-double/2D10-C10#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D11-C11#',
                'sections': ['magnetic-double/D11-C11#']
            },
            {'preimage': 'magnetic-double/2D12-C12#', 'sections': []},
            {'preimage': 'magnetic-double/2D1h-C1v#', 'sections': []},
            {'preimage': 'magnetic-double/2D2h-C2h#', 'sections': []},
            {'preimage': 'magnetic-double/2D3h-C3h#', 'sections': []},
            {'preimage': 'magnetic-double/2D4h-C4h#', 'sections': []},
            {'preimage': 'magnetic-double/2D5h-C5h#', 'sections': []},
            {'preimage': 'magnetic-double/2D6h-C6h#', 'sections': []},
            {'preimage': 'magnetic-double/2D7h-C7h#', 'sections': []},
            {'preimage': 'magnetic-double/2D8h-C8h#', 'sections': []},
            {'preimage': 'magnetic-double/2D9h-C9h#', 'sections': []},
            {'preimage': 'magnetic-double/2D10h-C10h#', 'sections': []},
            {'preimage': 'magnetic-double/2D11h-C11h#', 'sections': []},
            {'preimage': 'magnetic-double/2D12h-C12h#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D1d-S2#',
                'sections': ['magnetic-double/D1d-S2#', 'magnetic-double/D1d-S2b#']
            },
            {'preimage': 'magnetic-double/2D2d-S4#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D3d-S6#',
                'sections': ['magnetic-double/D3d-S6#', 'magnetic-double/D3d-S6b#']
            },
            {'preimage': 'magnetic-double/2D4d-S8#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D5d-S10#',
                'sections': ['magnetic-double/D5d-S10#', 'magnetic-double/D5d-S10b#']
            },
            {'preimage': 'magnetic-double/2D6d-S12#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D7d-S14#',
                'sections': ['magnetic-double/D7d-S14#', 'magnetic-double/D7d-S14b#']
            },
            {'preimage': 'magnetic-double/2D8d-S16#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D9d-S18#',
                'sections': ['magnetic-double/D9d-S18#', 'magnetic-double/D9d-S18b#']
            },
            {'preimage': 'magnetic-double/2D10d-S20#', 'sections': []},
            {
                'preimage': 'magnetic-double/2D11d-S22#',
                'sections': ['magnetic-double/D11d-S22#', 'magnetic-double/D11d-S22b#']
            },
            {'preimage': 'magnetic-double/2D12d-S24#', 'sections': []}
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': '1Ehg',
            'index': 'n',
            'symmetrized_cube': [{'corepresentation': '1Ehg', 'index': '3n', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2Ehg',
            'index': 'n',
            'symmetrized_cube': [{'corepresentation': '2Ehg', 'index': '3n', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2Eg', 'index': '2n', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1Ehu',
            'index': 'n',
            'symmetrized_cube': [{'corepresentation': '1Ehu', 'index': '3n', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1Eg', 'index': '2n', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2Ehu',
            'index': 'n',
            'symmetrized_cube': [{'corepresentation': '2Ehu', 'index': '3n', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2Eg', 'index': '2n', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2Cinfh#/character_functions/irrep_families',
    'vector_corepresentations': 'magnetic/Dinfh-Cinfh#/corepresentations',
    'vector_products': 'magnetic/Dinfh-Cinfh#/fusion'
}
