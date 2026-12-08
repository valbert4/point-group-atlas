# D5d-1p (D_5d1'): data/json/D5d-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A1g', 'A2g', 'E1g', 'E2g', 'A1u', 'A2u', 'E1u', 'E2u'],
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/7/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/9/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/10/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/11/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/13/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/14/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/15/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/15/couplings/2',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/16/couplings/1',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/17/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/18/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/19/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/19/couplings/2',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/20/couplings/1',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/21/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/21/couplings/2',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/22/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/23/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/24/couplings/1',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/25/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/25/couplings/2',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/26/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/27/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/28/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/29/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/30/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/31/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/32/couplings/0',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/33/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/33/couplings/2',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/34/couplings/1',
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
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/35/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/35/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D5d#/clebsch_gordan/products/35/couplings/2',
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
                Rational(1,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['C5'], ['C52'], ['C2'], ['i'], ['S10'], ['S103'], ['sd']],
        'rows': [['A1g'], ['A2g'], ['E1g'], ['E2g'], ['A1u'], ['A2u'], ['E1u'], ['E2u']]
    },
    'corepresentations': [
        {
            'N': 'rotation/D5d#/clebsch_gordan/products/0/couplings/0',
            'case': 'a',
            'irrep': 'A1g'
        },
        {
            'N': 'rotation/D5d#/clebsch_gordan/products/8/couplings/0',
            'case': 'a',
            'irrep': 'A2g'
        },
        {
            'N': 'rotation/D5d#/clebsch_gordan/products/15/couplings/0',
            'case': 'a',
            'irrep': 'E1g'
        },
        {
            'N': 'rotation/D5d#/clebsch_gordan/products/21/couplings/0',
            'case': 'a',
            'irrep': 'E2g'
        },
        {
            'N': 'rotation/D5d#/clebsch_gordan/products/26/couplings/0',
            'case': 'a',
            'irrep': 'A1u'
        },
        {
            'N': 'rotation/D5d#/clebsch_gordan/products/30/couplings/0',
            'case': 'a',
            'irrep': 'A2u'
        },
        {
            'N': 'rotation/D5d#/clebsch_gordan/products/33/couplings/0',
            'case': 'a',
            'irrep': 'E1u'
        },
        {
            'N': 'rotation/D5d#/clebsch_gordan/products/35/couplings/0',
            'case': 'a',
            'irrep': 'E2u'
        }
    ],
    'fusion': {
        'corepresentations': ['A1g', 'A2g', 'E1g', 'E2g', 'A1u', 'A2u', 'E1u', 'E2u'],
        'products': [
            {'a': 'A1g', 'b': 'A1g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2g', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E2g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A1u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E2g', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A1u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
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
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {'a': 'E1g', 'b': 'A1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'E1g', 'b': 'A2u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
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
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E2g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            },
            {'a': 'E2g', 'b': 'A1u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {'a': 'E2g', 'b': 'A2u', 'terms': [{'corepresentation': 'E2u', 'multiplicity': 1}]},
            {
                'a': 'E2g',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'E1u', 'multiplicity': 1},
                    {'corepresentation': 'E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2g',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'A1u', 'multiplicity': 1},
                    {'corepresentation': 'A2u', 'multiplicity': 1},
                    {'corepresentation': 'E1u', 'multiplicity': 1}
                ]
            },
            {'a': 'A1u', 'b': 'A1u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'A2u', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'E2u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'A2u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E2u', 'terms': [{'corepresentation': 'E2g', 'multiplicity': 1}]},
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
                    {'corepresentation': 'E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2u',
                'b': 'E2u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/D5d#',
        'abstract_type': 'Z_2 x Z_2 x Dih(10)',
        'alternative_names': [{'source': 'ChenGuLiuWen2013', 'symbol': 'D_5d x Z_2^T'}],
        'centralizer': {'normalizer_index': 10, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': [40, 13],
        'hermann_mauguin': "-5m1'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D5#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D5d#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D5d#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D5d#'
            }
        },
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "D_10h1'"},
        'preimage': 'magnetic-double/2D5d-1p#',
        'symbol': "D_5d1'",
        'symmetry_number': 'rotation/D5d#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D5d#/subduction_basis',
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
                'corepresentation': 'E1g',
                'dim': 2,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'exponents': '1,1'}], 'degree': 2},
                    {
                        'components': [{'exponents': '5,0', 'q': [1, 1]}, {'exponents': '0,5', 'q': [-1, 1]}],
                        'degree': 5,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D5d#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D5d#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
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
                    'denominator': 'rotation/D5d#/subduction_unitary/levels/1/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D5d#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients'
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
                    'denominator': 'rotation/D5d#/subduction_unitary/levels/2/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D5d#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients'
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
                    'denominator': 'rotation/D5d#/subduction_unitary/levels/3/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D5d#/subduction_unitary/levels/3/symmetric/generating_function/numerators/0/coefficients'
                }
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D5d#/subduction_o3/parities/g/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D5d#/subduction_o3/parities/u/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D5d#/subduction_o3/parities/g/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D5d#/subduction_o3/parities/u/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D5d#/subduction_o3/parities/g/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D5d#/subduction_o3/parities/u/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D5d#/subduction_o3/parities/g/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D5d#/subduction_o3/parities/u/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D5d#/subduction_o3/parities/g/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D5d#/subduction_o3/parities/u/table/4/A1g'
            }
        ],
        'rings': {
            'axial_even': 'rotation/D5#/invariants',
            'axial_odd': 'rotation/D5d#/invariants',
            'polar_even': 'rotation/D5d#/invariants',
            'polar_odd': 'rotation/D5d#/invariants'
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
                {'a': 2, 'b': 4, 'count': 12},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 0},
                {'a': 4, 'b': 2, 'count': 12},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {'a': 1, 'b': 3, 'basis': []},
                {'a': 2, 'b': 1, 'basis': []},
                'rotation/D5d#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D5d#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D5d#/invariants/vector_pairs/0/polynomials'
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
                    {'a': 2, 'b': 4, 'count': 12},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 12},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D5d#/invariants/vector_pairs/0/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D5d#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D5d#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D5d#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D5d#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D5d#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D5d#/invariants/vector_pairs/1/polynomials'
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
                    {'a': 2, 'b': 4, 'count': 12},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 12},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D5d#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D5d#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D5d#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 3},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 12},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 4},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 12},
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
                    'rotation/D5d#/invariants/vector_pairs/2/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D5d#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/D5d#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D5d-1p.json.gz',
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
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 2, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 2, 0, 1, 0, 1, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]}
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
                        {'corepresentation': 'E1g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'electric-toroidal': [1], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2, 0, 1, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]}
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
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1]},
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
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 2, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 2, 0, 1, 0, 1, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]}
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
                        {'corepresentation': 'E1g', 'multiplicity': 1}
                    ],
                    'odd': [{'corepresentation': 'A2g', 'multiplicity': 1}]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 1, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'electric-toroidal': [1], 'magnetic': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2, 0, 1, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]}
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
                    'electric': {'count': [2, 0, 4, 0, 6]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 2, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [2, 0, 2, 0, 2, 0, 3, 0, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 2, 0, 3, 0, 2, 0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 2, 0, 0, 0, 2, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [0, 0, 1, 0, 1, 0, 2, 0, 0, 0, 2]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1g', 'multiplicity': 3},
                        {'corepresentation': 'E1g', 'multiplicity': 3},
                        {'corepresentation': 'E2g', 'multiplicity': 3}
                    ],
                    'odd': [
                        {'corepresentation': 'A2g', 'multiplicity': 2},
                        {'corepresentation': 'E1g', 'multiplicity': 2},
                        {'corepresentation': 'E2g', 'multiplicity': 2}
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
                    'electric': {'count': [3, 0, 9, 0, 15]},
                    'electric-toroidal': {'count': [0, 3, 0, 9, 0]},
                    'magnetic': {'count': [0, 4, 0, 8, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 4, 0, 8]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [3, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 3, 0, 3]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 4]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 4]}
                }
            }
        ]
    },
    'permutation_representations': 'rotation/D5d#/permutation_representations',
    'schema': 'point-group-atlas/magnetic/group/1',
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'A1g': 1, 'A1u': 0, 'A2g': 0, 'A2u': 0, 'E1g': 0, 'E1u': 0, 'E2g': 0, 'E2u': 0},
            {'A1g': 0, 'A1u': 0, 'A2g': 1, 'A2u': 0, 'E1g': 1, 'E1u': 0, 'E2g': 0, 'E2u': 0},
            {'A1g': 1, 'A1u': 0, 'A2g': 0, 'A2u': 0, 'E1g': 1, 'E1u': 0, 'E2g': 1, 'E2u': 0},
            {'A1g': 0, 'A1u': 0, 'A2g': 1, 'A2u': 0, 'E1g': 1, 'E1u': 0, 'E2g': 2, 'E2u': 0},
            {'A1g': 1, 'A1u': 0, 'A2g': 0, 'A2u': 0, 'E1g': 2, 'E1u': 0, 'E2g': 2, 'E2u': 0},
            {'A1g': 1, 'A1u': 0, 'A2g': 2, 'A2u': 0, 'E1g': 2, 'E1u': 0, 'E2g': 2, 'E2u': 0},
            {'A1g': 2, 'A1u': 0, 'A2g': 1, 'A2u': 0, 'E1g': 3, 'E1u': 0, 'E2g': 2, 'E2u': 0}
        ],
        'u': [
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 0, 'E1g': 0, 'E1u': 0, 'E2g': 0, 'E2u': 0},
            {'A1g': 0, 'A1u': 0, 'A2g': 0, 'A2u': 1, 'E1g': 0, 'E1u': 1, 'E2g': 0, 'E2u': 0},
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 0, 'E1g': 0, 'E1u': 1, 'E2g': 0, 'E2u': 1},
            {'A1g': 0, 'A1u': 0, 'A2g': 0, 'A2u': 1, 'E1g': 0, 'E1u': 1, 'E2g': 0, 'E2u': 2},
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 0, 'E1g': 0, 'E1u': 2, 'E2g': 0, 'E2u': 2},
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 2, 'E1g': 0, 'E1u': 2, 'E2g': 0, 'E2u': 2},
            {'A1g': 0, 'A1u': 2, 'A2g': 0, 'A2u': 1, 'E1g': 0, 'E1u': 3, 'E2g': 0, 'E2u': 2}
        ]
    },
    'subduction_o3': 'rotation/D5d#/subduction_o3',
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
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n01',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n16',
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
                'record': 'rotation/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n03',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n16',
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
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n05',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n16',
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
                'record': 'magnetic/S2-C1#',
                'symbol': 'S_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n00'],
                'id': 'n07',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n16',
                'order': 2,
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n08',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n16',
                'order': 4,
                'record': 'rotation/C2h#',
                'symbol': 'C_2h'
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n09',
                'magnetic_type': 'II',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n16',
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
                'record': 'magnetic/S2-1p#',
                'symbol': "S_21'"
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n11',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n16',
                'order': 4,
                'record': 'magnetic/C1v-1p#',
                'symbol': "C_1v1'"
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n01', 'n06', 'n07'],
                'id': 'n12',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n16',
                'order': 4,
                'record': 'magnetic/C2h-C2#',
                'symbol': 'C_2h(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n02', 'n05', 'n07'],
                'id': 'n13',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n16',
                'order': 4,
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n03', 'n05', 'n06'],
                'id': 'n14',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n16',
                'order': 4,
                'record': 'magnetic/C2h-C1v#',
                'symbol': 'C_2h(C_1v)',
                'unitary': {'member': 2, 'node': 'n03'}
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n15',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n31',
                'order': 5,
                'record': 'rotation/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'n16',
                'class_size': 5,
                'covers': ['n08', 'n09', 'n10', 'n11', 'n12', 'n13', 'n14'],
                'id': 'n16',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n16',
                'order': 8,
                'record': 'magnetic/C2h-1p#',
                'symbol': "C_2h1'"
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n01', 'n15'],
                'id': 'n17',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n31',
                'order': 10,
                'record': 'rotation/D5#',
                'symbol': 'D_5'
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n02', 'n15'],
                'id': 'n18',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n31',
                'order': 10,
                'record': 'rotation/S10#',
                'symbol': 'S_10'
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n03', 'n15'],
                'id': 'n19',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n31',
                'order': 10,
                'record': 'rotation/C5v#',
                'symbol': 'C_5v'
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n04', 'n15'],
                'id': 'n20',
                'magnetic_type': 'II',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n31',
                'order': 10,
                'record': 'magnetic/C5-1p#',
                'symbol': "C_51'"
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n05', 'n15'],
                'id': 'n21',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n31',
                'order': 10,
                'record': 'magnetic/D5-C5#',
                'symbol': 'D_5(C_5)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n06', 'n15'],
                'id': 'n22',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n31',
                'order': 10,
                'record': 'magnetic/S10-C5#',
                'symbol': 'S_10(C_5)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n07', 'n15'],
                'id': 'n23',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n31',
                'order': 10,
                'record': 'magnetic/C5v-C5#',
                'symbol': 'C_5v(C_5)',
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
                'order': 20,
                'record': 'rotation/D5d#',
                'symbol': 'D_5d'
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
                'order': 20,
                'record': 'magnetic/D5-1p#',
                'symbol': "D_51'"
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
                'order': 20,
                'record': 'magnetic/S10-1p#',
                'symbol': "S_101'"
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
                'order': 20,
                'record': 'magnetic/C5v-1p#',
                'symbol': "C_5v1'"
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
                'order': 20,
                'record': 'magnetic/D5d-D5#',
                'symbol': 'D_5d(D_5)',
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
                'order': 20,
                'record': 'magnetic/D5d-S10#',
                'symbol': 'D_5d(S_10)',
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
                'order': 20,
                'record': 'magnetic/D5d-C5v#',
                'symbol': 'D_5d(C_5v)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'centralizer': 'n10',
                'class_size': 1,
                'covers': ['n16', 'n24', 'n25', 'n26', 'n27', 'n28', 'n29', 'n30'],
                'id': 'n31',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n31',
                'order': 40,
                'record': 'magnetic/D5d-1p#',
                'symbol': "D_5d1'"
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
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E1g',
            'symmetrized_cube': [
                {'corepresentation': 'E1g', 'multiplicity': 1},
                {'corepresentation': 'E2g', 'multiplicity': 1}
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
                {'corepresentation': 'E1g', 'multiplicity': 1},
                {'corepresentation': 'E2g', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E1g', 'multiplicity': 1}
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
            'antisymmetrized_square': [{'corepresentation': 'A2g', 'multiplicity': 1}],
            'corepresentation': 'E1u',
            'symmetrized_cube': [
                {'corepresentation': 'E1u', 'multiplicity': 1},
                {'corepresentation': 'E2u', 'multiplicity': 1}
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
                {'corepresentation': 'E1u', 'multiplicity': 1},
                {'corepresentation': 'E2u', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E1g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/D5d#/character_table/irreps',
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
                'axial_even': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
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
                'axial_even': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 13, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 10, '2,1': 3, '2,2': 13, '3,1': 10},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 13, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 13, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 5], 'numerator': [1, 0, 1, 2, 1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 1, 0, 1, 1, 1, 0, 2]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 13, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 10, '2,1': 3, '2,2': 13, '3,1': 10},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 13, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 13, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E2g',
            'series': {
                'axial_even': {'denominator': [2, 2, 5], 'numerator': [1, 1, 1, 0, 1, 1, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 1, 0, 1, 1, 2, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 2, 0, 0, 0, 1]}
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
                'axial_even': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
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
                'axial_even': {'denominator': [2, 2, 5], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 13, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 3, '1,3': 10, '2,1': 3, '2,2': 13, '3,1': 10},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 13, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 13, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 5], 'numerator': [1, 0, 1, 2, 1, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 1, 0, 1, 1, 1, 0, 2]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 1, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 13, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 10, '2,1': 3, '2,2': 13, '3,1': 10},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 13, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 13, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E2u',
            'series': {
                'axial_even': {'denominator': [2, 2, 5], 'numerator': [1, 1, 1, 0, 1, 1, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 1, 0, 1, 1, 2, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 0, 1, 0, 2, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 7, '1,3': 0, '2,1': 0, '2,2': 26, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 7, '1,3': 20, '2,1': 7, '2,2': 26, '3,1': 20},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 7, '2,2': 26, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 8, '2,1': 0, '2,2': 26, '3,1': 8},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2, 5], 'numerator': [2, 1, 2, 2, 2, 1, 2]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [2, 2, 2, 0, 2, 2, 3, 1, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [2, 0, 2, 0, 2, 0, 3, 0, 2, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [2, 0, 2, 0, 2, 0, 3, 0, 2, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 20, '1,3': 0, '2,1': 0, '2,2': 60, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 15, '1,2': 20, '1,3': 48, '2,1': 20, '2,2': 60, '3,1': 48},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 20, '2,2': 60, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 8, '1,2': 0, '1,3': 28, '2,1': 0, '2,2': 60, '3,1': 28},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [3, 0, 3]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [3, 4, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [3, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [3, 0, 3]}
            }
        }
    ]
}
