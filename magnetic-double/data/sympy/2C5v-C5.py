# 2C5v-C5 (2C_5v(C_5)): data/json/2C5v-C5.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'bsv',
            'element_order': 2,
            'inverse_class': 'bsv',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A', '1E1', '2E1', '1E2', '2E2', 'A5h', '1E1h', '2E1h', '1E3h', '2E3h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A5h',
                'couplings': [
                    {
                        'c': 'A5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': 'A5h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': 'A5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': 'A5h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': 'A5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': 'A5h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': 'A5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': 'A5h',
                'couplings': [
                    {
                        'c': '1E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': 'A5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A5h',
                'b': 'A5h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A5h',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A5h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A5h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A5h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'couplings': [
                    {
                        'c': '2E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '1E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'couplings': [
                    {
                        'c': '2E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/37/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/38/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3h',
                'b': '2E3h',
                'couplings': [
                    {
                        'c': '1E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5#/clebsch_gordan/products/39/couplings/0',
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
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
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
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,5)) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,5)) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
            ]
        ],
        'classes': [['E'], ['bE'], ['C5'], ['bC5'], ['C52'], ['bC52'], ['C53'], ['bC53'], ['C54'], ['bC54']],
        'rows': [['A5h'], ['1E1h'], ['2E1h'], ['1E3h'], ['2E3h']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A5h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E3h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E3h'
        }
    ],
    'frame': 'magnetic/C5v-C5#/frame',
    'fusion': {
        'corepresentations': ['A', '1E1', '2E1', '1E2', '2E2', 'A5h', '1E1h', '2E1h', '1E3h', '2E3h'],
        'products': [
            {'a': 'A', 'b': 'A5h', 'terms': [{'corepresentation': 'A5h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E1h', 'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E1h', 'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E3h', 'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E3h', 'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]},
            {
                'a': '1E1',
                'b': 'A5h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '1E3h',
                'terms': [{'corepresentation': 'A5h', 'multiplicity': 1}]
            },
            {
                'a': '1E1',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': 'A5h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E1',
                'b': '2E3h',
                'terms': [{'corepresentation': 'A5h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': 'A5h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E1h',
                'terms': [{'corepresentation': 'A5h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '1E2',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': 'A5h',
                'terms': [{'corepresentation': '1E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E3h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E1h',
                'terms': [{'corepresentation': 'A5h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E1h', 'multiplicity': 1}]
            },
            {
                'a': '2E2',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E3h', 'multiplicity': 1}]
            },
            {'a': 'A5h', 'b': 'A5h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': 'A5h',
                'b': '1E1h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': 'A5h',
                'b': '2E1h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': 'A5h',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': 'A5h',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '1E1h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {'a': '1E1h', 'b': '2E1h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '1E1h',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            },
            {
                'a': '1E1h',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E1h',
                'terms': [{'corepresentation': '2E1', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '1E3h',
                'terms': [{'corepresentation': '1E1', 'multiplicity': 1}]
            },
            {
                'a': '2E1h',
                'b': '2E3h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {
                'a': '1E3h',
                'b': '1E3h',
                'terms': [{'corepresentation': '2E2', 'multiplicity': 1}]
            },
            {'a': '1E3h', 'b': '2E3h', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {
                'a': '2E3h',
                'b': '2E3h',
                'terms': [{'corepresentation': '1E2', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2C5v#',
        'H': 'double/2C5#',
        'abstract_type': 'Dih(20)',
        'centralizer': {'normalizer_index': 20, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/C5v-C5#',
        'gap_smallgroup_id': [20, 4],
        'hermann_mauguin': "^d5m'",
        'magnetic_type': 'III',
        'node': 'n04',
        'normalizer': {'index': 8, 'symbol': "2D_10h1'"},
        'symbol': '2C_5v(C_5)'
    },
    'level_operators': [],
    'monomorphism': {'map': [0, 1, 2, 3, 6, 7, 8, 9, 4, 5]},
    'representative': 10,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C5', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC5', 'elements': [3, 5], 'sign': 1},
        {'class': 'C52', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC52', 'elements': [7, 9], 'sign': 1},
        {'class': 'sv', 'elements': [10, 12, 14, 16, 18], 'sign': -1},
        {'class': 'bsv', 'elements': [11, 13, 15, 17, 19], 'sign': -1}
    ],
    'splitting': [
        {
            'irrep': 'E1h',
            'terms': [
                {'corepresentation': '1E1h', 'multiplicity': 1},
                {'corepresentation': '2E1h', 'multiplicity': 1}
            ]
        },
        {
            'irrep': 'E3h',
            'terms': [
                {'corepresentation': '1E3h', 'multiplicity': 1},
                {'corepresentation': '2E3h', 'multiplicity': 1}
            ]
        },
        {'irrep': '1E5h', 'terms': [{'corepresentation': 'A5h', 'multiplicity': 2}]}
    ],
    'subduction_corepresentations': {
        'g': [
            {'1E1h': 1, '1E3h': 0, '2E1h': 1, '2E3h': 0, 'A5h': 0},
            {'1E1h': 1, '1E3h': 1, '2E1h': 1, '2E3h': 1, 'A5h': 0},
            {'1E1h': 1, '1E3h': 1, '2E1h': 1, '2E3h': 1, 'A5h': 2},
            {'1E1h': 1, '1E3h': 2, '2E1h': 1, '2E3h': 2, 'A5h': 2},
            {'1E1h': 2, '1E3h': 2, '2E1h': 2, '2E3h': 2, 'A5h': 2},
            {'1E1h': 3, '1E3h': 2, '2E1h': 3, '2E3h': 2, 'A5h': 2},
            {'1E1h': 3, '1E3h': 3, '2E1h': 3, '2E3h': 3, 'A5h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1h': 1, '1E3h': 0, '2E1h': 1, '2E3h': 0, 'A5h': 0},
            {'1E1h': 1, '1E3h': 1, '2E1h': 1, '2E3h': 1, 'A5h': 0},
            {'1E1h': 1, '1E3h': 1, '2E1h': 1, '2E3h': 1, 'A5h': 2},
            {'1E1h': 1, '1E3h': 2, '2E1h': 1, '2E3h': 2, 'A5h': 2},
            {'1E1h': 2, '1E3h': 2, '2E1h': 2, '2E3h': 2, 'A5h': 2},
            {'1E1h': 3, '1E3h': 2, '2E1h': 3, '2E3h': 2, 'A5h': 2},
            {'1E1h': 3, '1E3h': 3, '2E1h': 3, '2E3h': 3, 'A5h': 2}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/C5v-C5#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n09',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n09',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n04',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n04',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n04',
                'class_size': 5,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n04',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n09',
                'order': 5,
                'record': 'double/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'n06',
                'class_size': 1,
                'covers': ['n01', 'n05'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n09',
                'order': 10,
                'record': 'double/2C5#',
                'symbol': '2C_5'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n02', 'n05'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n09',
                'order': 10,
                'record': 'magnetic-double/C5v-C5#',
                'symbol': 'C_5v(C_5)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n03', 'n05'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n09',
                'order': 10,
                'record': 'magnetic-double/C5v-C5#',
                'symbol': 'C_5v(C_5)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n04', 'n06', 'n07', 'n08'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n09',
                'order': 20,
                'record': 'magnetic-double/2C5v-C5#',
                'symbol': '2C_5v(C_5)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A5h',
            'symmetrized_cube': [{'corepresentation': 'A5h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1h',
            'symmetrized_cube': [{'corepresentation': '1E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1h',
            'symmetrized_cube': [{'corepresentation': '2E3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E3h',
            'symmetrized_cube': [{'corepresentation': '2E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E2', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E3h',
            'symmetrized_cube': [{'corepresentation': '1E1h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E2', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C5#/character_table/irreps',
    'vector_corepresentations': 'magnetic/C5v-C5#/corepresentations',
    'vector_products': 'magnetic/C5v-C5#/fusion'
}
