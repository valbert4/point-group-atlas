# D4h-C4h (D_4h(C_4h)): data/json/D4h-C4h.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['Ag', 'Bg', '1E1g', '2E1g', 'Au', 'Bu', '1E1u', '2E1u'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': 'Ag',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'Bg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E1g',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E1g',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'Au',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'Bu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E1u',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E1u',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': 'Bg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E1g',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E1g',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': 'Au',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': 'Bu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E1u',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E1u',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E1g',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E1g',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': 'Au',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': 'Bu',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E1u',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '2E1u',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E1g',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': 'Au',
                'couplings': [
                    {
                        'c': '2E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': 'Bu',
                'couplings': [
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '1E1u',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1g',
                'b': '2E1u',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'Au',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/26/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'Bu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/27/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E1u',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/28/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E1u',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/29/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': 'Bu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/30/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E1u',
                'couplings': [
                    {
                        'c': '2E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E1u',
                'couplings': [
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/32/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E1u',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/33/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '2E1u',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/34/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1u',
                'b': '2E1u',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C4h#/clebsch_gordan/products/35/couplings/0',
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
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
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
                Rational(-1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1)
            ],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ]
        ],
        'classes': [['E'], ['C4'], ['C2'], ['C43'], ['i'], ['sh'], ['S4'], ['S43']],
        'rows': [['Ag'], ['Bg'], ['1E1g'], ['2E1g'], ['Au'], ['Bu'], ['1E1u'], ['2E1u']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'Ag'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'Bg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1g'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1g'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'Au'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'Bu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1u'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1u'
        }
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n20'
    },
    'fusion': {
        'corepresentations': ['Ag', 'Bg', '1E1g', '2E1g', 'Au', 'Bu', '1E1u', '2E1u'],
        'products': [
            {'a': 'Ag', 'b': 'Ag', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]},
            {'a': 'Ag', 'b': 'Bg', 'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]},
            {
                'a': 'Ag',
                'b': '1E1g',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E1g',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {'a': 'Ag', 'b': 'Au', 'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]},
            {'a': 'Ag', 'b': 'Bu', 'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]},
            {
                'a': 'Ag',
                'b': '1E1u',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E1u',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {'a': 'Bg', 'b': 'Bg', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]},
            {
                'a': 'Bg',
                'b': '1E1g',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E1g',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {'a': 'Bg', 'b': 'Au', 'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]},
            {'a': 'Bg', 'b': 'Bu', 'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]},
            {
                'a': 'Bg',
                'b': '1E1u',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E1u',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E1g',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E1g',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': 'Au',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': 'Bu',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '1E1u',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': '2E1u',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E1g',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': 'Au',
                'terms': [{'corepresentation': '2E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': 'Bu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '1E1u',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E1g',
                'b': '2E1u',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {'a': 'Au', 'b': 'Au', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]},
            {'a': 'Au', 'b': 'Bu', 'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]},
            {
                'a': 'Au',
                'b': '1E1u',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E1u',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {'a': 'Bu', 'b': 'Bu', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]},
            {
                'a': 'Bu',
                'b': '1E1u',
                'terms': [{'corepresentation': '2E1g', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E1u',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '1E1u',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': '2E1u',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '2E1u',
                'b': '2E1u',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'rotation/D4h#',
        'H': 'rotation/C4h#',
        'abstract_type': 'rotation/D4h#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'A2g',
                'jahn': 'aeV',
                'properties': ['the magnetization'],
                'spaces': ['axial-1']
            },
            {
                'irrep': 'A2g',
                'jahn': 'a{V2}',
                'properties': [
                    'the spontaneous Hall effect',
                    'the spontaneous Righi\u2013Leduc effect',
                    'the spontaneous Faraday effect'
                ],
                'spaces': ['axial-1']
            },
            {
                'irrep': 'A2g',
                'jahn': 'aV2',
                'properties': [
                    'the electrotoroidic effect',
                    'the spontaneous Nernst effect',
                    'the spontaneous Ettingshausen effect'
                ],
                'spaces': ['polar-2', 'axial-1']
            },
            {
                'irrep': 'A2u',
                'jahn': 'aeV[V2]',
                'properties': [
                    'piezomagnetism',
                    'the real part of second-harmonic generation by a magnetic dipole',
                    'the magnetoelectric effect quadratic in the electric field'
                ],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'A2g',
                'jahn': 'ae[V2]V',
                'properties': ['linear magnetoresistance', 'the magneto-optic Kerr effect'],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'A2u',
                'jahn': 'aeV3',
                'properties': [
                    'the linear magneto-Seebeck effect',
                    'the linear magneto-Peltier effect',
                    'the real part of the second-order susceptibility of a magnetic dipole'
                ],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'A2g',
                'jahn': 'a{V2}[V2]',
                'properties': [
                    'the quadratic anomalous Hall effect',
                    'the quadratic magneto-optic Kerr effect',
                    'nonmutual optical activity'
                ],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'A2g',
                'jahn': 'aV4',
                'properties': ['the imaginary part of the third-order susceptibility'],
                'spaces': ['polar-2', 'axial-1', 'electrogyration', 'electrogyration', 'photoelastic']
            },
            {
                'irrep': 'A2g',
                'jahn': 'aV2[V2]',
                'properties': [
                    'the imaginary part of second-harmonic generation induced by an electric field'
                ],
                'spaces': ['electrogyration', 'photoelastic']
            },
            {
                'irrep': 'A2g',
                'jahn': 'aV[V3]',
                'properties': ['the imaginary part of third-harmonic generation'],
                'spaces': ['third-harmonic']
            }
        ],
        'antiunitary_character': 'A2g',
        'centralizer': {'normalizer_index': 8, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': 'rotation/D4h#/group/gap_smallgroup_id',
        'hermann_mauguin': "4/mm'm'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D4#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C4v#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D4h#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D4h#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n20',
        'normalizer': {'index': 4, 'symbol': "D_8h1'"},
        'preimage': 'magnetic-double/2D4h-C4h#',
        'symbol': 'D_4h(C_4h)',
        'symmetry_number': 'rotation/D4h#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D4h#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'Ag',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'Bg',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E1g',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '4'}], 'degree': 4}],
                'hilbert_series': {'denominator': [4], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E1g',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '4'}], 'degree': 4}],
                'hilbert_series': {'denominator': [4], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'Au',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'Bu',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E1u',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '4'}], 'degree': 4}],
                'hilbert_series': {'denominator': [4], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E1u',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '4'}], 'degree': 4}],
                'hilbert_series': {'denominator': [4], 'numerator': [1]}
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/g/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/u/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/g/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/u/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/g/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/u/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/g/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/u/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/g/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/u/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/g/table/0/A2g'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/u/table/1/A2g'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/g/table/2/A2g'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/u/table/3/A2g'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/g/table/4/A2g'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/u/table/0/A2g'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/g/table/1/A2g'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/u/table/2/A2g'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/g/table/3/A2g'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D4h#/subduction_o3/parities/u/table/4/A2g'
            }
        ],
        'rings': {
            'axial_even': 'rotation/D4#/invariants',
            'axial_odd': 'rotation/C4v#/invariants',
            'polar_even': 'rotation/D4h#/invariants',
            'polar_odd': 'rotation/D4h#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 0},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 0},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 3},
                {'a': 2, 'b': 2, 'count': 7},
                {'a': 2, 'b': 3, 'count': 9},
                {'a': 2, 'b': 4, 'count': 15},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 7},
                {'a': 4, 'b': 2, 'count': 15},
                {'a': 5, 'b': 1, 'count': 0}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {'a': 1, 'b': 3, 'basis': []},
                {
                    'a': 2,
                    'b': 1,
                    'basis': [
                        {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                        {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                        {'0,0,2;0,0,1': Rational(1,1)}
                    ]
                },
                'rotation/D4h#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D4h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D4h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 1},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 3},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 7},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 7},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 15},
                    {'a': 3, 'b': 1, 'count': 3},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 11},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 15},
                    {'a': 5, 'b': 1, 'count': 7}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'0,1,0;1,0,0': Rational(-1,1), '1,0,0;0,1,0': Rational(1,1)}]
                    },
                    {'a': 1, 'b': 2, 'basis': []},
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'0,1,0;1,2,0': Rational(-1,1), '1,0,0;2,1,0': Rational(1,1)},
                            {'0,1,0;3,0,0': Rational(-1,1), '1,0,0;0,3,0': Rational(1,1)},
                            {'0,1,0;1,0,2': Rational(-1,1), '1,0,0;0,1,2': Rational(1,1)}
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D4h#/invariants/vector_pairs/0/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'0,3,0;1,0,0': Rational(-1,1), '3,0,0;0,1,0': Rational(1,1)},
                            {'1,2,0;0,1,0': Rational(-1,1), '2,1,0;1,0,0': Rational(1,1)},
                            {'0,1,2;1,0,0': Rational(-1,1), '1,0,2;0,1,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/D4h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D4h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D4h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D4h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D4h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D4h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 3},
                    {'a': 2, 'b': 2, 'count': 7},
                    {'a': 2, 'b': 3, 'count': 9},
                    {'a': 2, 'b': 4, 'count': 15},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 7},
                    {'a': 4, 'b': 2, 'count': 15},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    'rotation/D4h#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D4h#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D4h#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 1},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 3},
                    {'a': 1, 'b': 4, 'count': 4},
                    {'a': 1, 'b': 5, 'count': 7},
                    {'a': 2, 'b': 1, 'count': 3},
                    {'a': 2, 'b': 2, 'count': 7},
                    {'a': 2, 'b': 3, 'count': 9},
                    {'a': 2, 'b': 4, 'count': 15},
                    {'a': 3, 'b': 1, 'count': 3},
                    {'a': 3, 'b': 2, 'count': 5},
                    {'a': 3, 'b': 3, 'count': 11},
                    {'a': 4, 'b': 1, 'count': 7},
                    {'a': 4, 'b': 2, 'count': 15},
                    {'a': 5, 'b': 1, 'count': 7}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'0,1,0;1,0,0': Rational(-1,1), '1,0,0;0,1,0': Rational(1,1)}]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [{'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)}]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'0,1,0;1,2,0': Rational(-1,1), '1,0,0;2,1,0': Rational(1,1)},
                            {'0,1,0;3,0,0': Rational(-1,1), '1,0,0;0,3,0': Rational(1,1)},
                            {'0,1,0;1,0,2': Rational(-1,1), '1,0,0;0,1,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    'rotation/D4h#/invariants/vector_pairs/2/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'0,3,0;1,0,0': Rational(-1,1), '3,0,0;0,1,0': Rational(1,1)},
                            {'1,2,0;0,1,0': Rational(-1,1), '2,1,0;1,0,0': Rational(1,1)},
                            {'0,1,2;1,0,0': Rational(-1,1), '1,0,2;0,1,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/C4v#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/C4v#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D4h-C4h.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Ag',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Bg',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E1g',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E1g',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Au',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Bu',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E1u',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E1u',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 1, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 3},
                        {'irrep': 'B1g', 'multiplicity': 1},
                        {'irrep': 'B2g', 'multiplicity': 1},
                        {'irrep': 'E1g', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 7,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 0, 7, 0, 12]},
                    'electric-toroidal': {'count': [0, 2, 0, 6, 0]},
                    'magnetic': {'count': [0, 5, 0, 9, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 4, 0, 9]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [3, 0, 4, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 2, 0, 4, 0, 3]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 5, 0, 4]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 0, 4, 0, 5]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 6},
                        {'irrep': 'A2g', 'multiplicity': 1},
                        {'irrep': 'B1g', 'multiplicity': 3},
                        {'irrep': 'B2g', 'multiplicity': 3},
                        {'irrep': 'E1g', 'multiplicity': 6}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 18,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [6, 0, 18, 0, 31]},
                    'electric-toroidal': {'count': [0, 7, 0, 19, 0]},
                    'magnetic': {'count': [0, 12, 0, 24, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 13, 0, 26]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [6, 0, 12, 0, 7]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [0, 7, 0, 12, 0, 6]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 12, 0, 12, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [1, 0, 12, 0, 12]}
                }
            }
        ]
    },
    'level_operators': [],
    'orbifold': {
        'G': 'rotation/D4h#/orbifold',
        'H': 'rotation/C4h#/orbifold',
        'images': {
            'axial_even': 'rotation/D4#/orbifold',
            'axial_odd': 'rotation/C4v#/orbifold',
            'polar_even': 'rotation/D4h#/orbifold',
            'polar_odd': 'rotation/D4h#/orbifold'
        }
    },
    'permutation_representations': 'rotation/D4h#/permutation_representations',
    'representative': 4,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C4', 'elements': [1, 2], 'sign': 1},
        {'class': 'C2', 'elements': [3], 'sign': 1},
        {'class': 'C2p', 'elements': [4, 5], 'sign': -1},
        {'class': 'C2pp', 'elements': [6, 7], 'sign': -1},
        {'class': 'i', 'elements': [8], 'sign': 1},
        {'class': 'sh', 'elements': [9], 'sign': 1},
        {'class': 'S4', 'elements': [10, 11], 'sign': 1},
        {'class': 'sv', 'elements': [12, 13], 'sign': -1},
        {'class': 'sd', 'elements': [14, 15], 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Ag',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1g',
            'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Ag',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'A2g',
            'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Bg',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'B1g',
            'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Bg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B2g',
            'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E1g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E1g',
            'terms': [
                {'corepresentation': '1E1g', 'multiplicity': 1},
                {'corepresentation': '2E1g', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Au',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1u',
            'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Au',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'A2u',
            'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Bu',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'B1u',
            'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Bu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B2u',
            'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1u',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E1u',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'E1u',
            'terms': [
                {'corepresentation': '1E1u', 'multiplicity': 1},
                {'corepresentation': '2E1u', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 121,
            'blocks': [
                {
                    'J': 0,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 1,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(-1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 3},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Bu',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '1E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 9}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': '2E1u',
                    'dim': 1,
                    'from': {'irrep': 'E1u', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -9}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(-1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 10}, {'e': Rational(1,1), 'm': -10}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Bg',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 3},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 10}, {'e': Rational(-1,1), 'm': -10}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E1g',
                    'dim': 1,
                    'from': {'irrep': 'E1g', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -9}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/D4h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'1E1g': 0, '1E1u': 0, '2E1g': 0, '2E1u': 0, 'Ag': 1, 'Au': 0, 'Bg': 0, 'Bu': 0},
            {'1E1g': 1, '1E1u': 0, '2E1g': 1, '2E1u': 0, 'Ag': 1, 'Au': 0, 'Bg': 0, 'Bu': 0},
            {'1E1g': 1, '1E1u': 0, '2E1g': 1, '2E1u': 0, 'Ag': 1, 'Au': 0, 'Bg': 2, 'Bu': 0},
            {'1E1g': 2, '1E1u': 0, '2E1g': 2, '2E1u': 0, 'Ag': 1, 'Au': 0, 'Bg': 2, 'Bu': 0},
            {'1E1g': 2, '1E1u': 0, '2E1g': 2, '2E1u': 0, 'Ag': 3, 'Au': 0, 'Bg': 2, 'Bu': 0},
            {'1E1g': 3, '1E1u': 0, '2E1g': 3, '2E1u': 0, 'Ag': 3, 'Au': 0, 'Bg': 2, 'Bu': 0},
            {'1E1g': 3, '1E1u': 0, '2E1g': 3, '2E1u': 0, 'Ag': 3, 'Au': 0, 'Bg': 4, 'Bu': 0}
        ],
        'u': [
            {'1E1g': 0, '1E1u': 0, '2E1g': 0, '2E1u': 0, 'Ag': 0, 'Au': 1, 'Bg': 0, 'Bu': 0},
            {'1E1g': 0, '1E1u': 1, '2E1g': 0, '2E1u': 1, 'Ag': 0, 'Au': 1, 'Bg': 0, 'Bu': 0},
            {'1E1g': 0, '1E1u': 1, '2E1g': 0, '2E1u': 1, 'Ag': 0, 'Au': 1, 'Bg': 0, 'Bu': 2},
            {'1E1g': 0, '1E1u': 2, '2E1g': 0, '2E1u': 2, 'Ag': 0, 'Au': 1, 'Bg': 0, 'Bu': 2},
            {'1E1g': 0, '1E1u': 2, '2E1g': 0, '2E1u': 2, 'Ag': 0, 'Au': 3, 'Bg': 0, 'Bu': 2},
            {'1E1g': 0, '1E1u': 3, '2E1g': 0, '2E1u': 3, 'Ag': 0, 'Au': 3, 'Bg': 0, 'Bu': 2},
            {'1E1g': 0, '1E1u': 3, '2E1g': 0, '2E1u': 3, 'Ag': 0, 'Au': 3, 'Bg': 0, 'Bu': 4}
        ]
    },
    'subduction_o3': 'rotation/C4h#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/D4h#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {'magnetic_type': 'I', 'node': 'n01', 'record': 'rotation/C2#', 'symbol': 'C_2'},
            {
                'magnetic_type': 'III',
                'node': 'n02',
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n03',
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n04', 'record': 'rotation/S2#', 'symbol': 'S_2'},
            {'magnetic_type': 'I', 'node': 'n05', 'record': 'rotation/C1v#', 'symbol': 'C_1v'},
            {
                'magnetic_type': 'III',
                'node': 'n06',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n07',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n08', 'record': 'rotation/C4#', 'symbol': 'C_4'},
            {
                'magnetic_type': 'III',
                'node': 'n09',
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n10',
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {'magnetic_type': 'I', 'node': 'n11', 'record': 'rotation/C2h#', 'symbol': 'C_2h'},
            {'magnetic_type': 'I', 'node': 'n12', 'record': 'rotation/S4#', 'symbol': 'S_4'},
            {
                'magnetic_type': 'III',
                'node': 'n13',
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n14',
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n15',
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n16',
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n17',
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n18',
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n19',
                'record': 'magnetic/D4-C4#',
                'symbol': 'D_4(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {'magnetic_type': 'I', 'node': 'n20', 'record': 'rotation/C4h#', 'symbol': 'C_4h'},
            {
                'magnetic_type': 'III',
                'node': 'n21',
                'record': 'magnetic/C4v-C4#',
                'symbol': 'C_4v(C_4)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n22',
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n23',
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n24',
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n11'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n25',
                'record': 'magnetic/D2d-S4#',
                'symbol': 'D_2d(S_4)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n26',
                'record': 'magnetic/D4h-C4h#',
                'symbol': 'D_4h(C_4h)',
                'unitary': {'member': 0, 'node': 'n20'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'Ag',
            'symmetrized_cube': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'Bg',
            'symmetrized_cube': [{'corepresentation': 'Bg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1g',
            'symmetrized_cube': [{'corepresentation': '2E1g', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1g',
            'symmetrized_cube': [{'corepresentation': '1E1g', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'Au',
            'symmetrized_cube': [{'corepresentation': 'Au', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'Bu',
            'symmetrized_cube': [{'corepresentation': 'Bu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1u',
            'symmetrized_cube': [{'corepresentation': '2E1u', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1u',
            'symmetrized_cube': [{'corepresentation': '1E1u', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'rotation/C4h#/character_table/irreps',
    'vector_series': [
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
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Ag',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Bg',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Au',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Bu',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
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
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 3, '2,1': 0, '2,2': 7, '3,1': 3},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 23, '1,3': 0, '2,1': 0, '2,2': 47, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 23, '1,3': 37, '2,1': 23, '2,2': 47, '3,1': 37},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 23, '2,2': 47, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 0, '1,3': 31, '2,1': 0, '2,2': 47, '3,1': 31},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [3, 2, 4, 4, 2, 3]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [3, 2, 2, 2]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [3, 0, 4, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [3, 0, 4, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 61, '1,3': 0, '2,1': 0, '2,2': 123, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 31, '1,2': 61, '1,3': 99, '2,1': 61, '2,2': 123, '3,1': 99},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 61, '2,2': 123, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 26, '1,2': 0, '1,3': 89, '2,1': 0, '2,2': 123, '3,1': 89},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 4], 'numerator': [6, 1, 11, 1, 6]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [6, 6, 6, 6, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [6, 0, 12, 0, 7]},
                'polar_odd': {'denominator': [2, 2, 4], 'numerator': [6, 0, 12, 0, 7]}
            }
        }
    ]
}
