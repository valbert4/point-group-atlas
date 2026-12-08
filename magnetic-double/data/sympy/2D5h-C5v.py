# 2D5h-C5v (2D_5h(C_5v)): data/json/2D5h-C5v.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': True,
            'class': 'C2',
            'element_order': 2,
            'inverse_class': 'C2',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'sh',
            'element_order': 2,
            'inverse_class': 'sh',
            'power_map': 'E'
        },
        {
            'ambivalent': False,
            'class': 'S5',
            'element_order': 10,
            'inverse_class': 'bS5',
            'power_map': 'C52'
        },
        {
            'ambivalent': False,
            'class': 'bS5',
            'element_order': 10,
            'inverse_class': 'S5',
            'power_map': 'C52'
        },
        {
            'ambivalent': False,
            'class': 'S53',
            'element_order': 10,
            'inverse_class': 'bS53',
            'power_map': 'bC5'
        },
        {
            'ambivalent': False,
            'class': 'bS53',
            'element_order': 10,
            'inverse_class': 'S53',
            'power_map': 'bC5'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'E1', 'E2', 'E1h', 'E3h', '1E5h', '2E5h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/8/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/9/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/9/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': '1E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/12/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': '2E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/12/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/13/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/16/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/16/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/17/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/20/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/20/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '1E5h',
                'couplings': [
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E5h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E5h',
                'b': '2E5h',
                'couplings': [
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C5v#/clebsch_gordan/products/25/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ]
        ],
        'classes': [['E'], ['bE'], ['C5'], ['bC5'], ['C52'], ['bC52'], ['sv'], ['bsv']],
        'rows': [['E1h'], ['E3h'], ['1E5h'], ['2E5h']]
    },
    'corepresentations': [
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1h'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E3h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E5h'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E5h'
        }
    ],
    'frame': 'magnetic/D5h-C5v#/frame',
    'fusion': {
        'corepresentations': ['A1', 'A2', 'E1', 'E2', 'E1h', 'E3h', '1E5h', '2E5h'],
        'products': [
            {'a': 'A1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {
                'a': 'A1',
                'b': '1E5h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': 'A1',
                'b': '2E5h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {'a': 'A2', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {
                'a': 'A2',
                'b': '1E5h',
                'terms': [{'corepresentation': '2E5h', 'multiplicity': 1}]
            },
            {
                'a': 'A2',
                'b': '2E5h',
                'terms': [{'corepresentation': '1E5h', 'multiplicity': 1}]
            },
            {
                'a': 'E1',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1},
                    {'corepresentation': '2E5h', 'multiplicity': 1}
                ]
            },
            {'a': 'E1', 'b': '1E5h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'E1', 'b': '2E5h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {
                'a': 'E2',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': '1E5h', 'multiplicity': 1},
                    {'corepresentation': '2E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {'a': 'E2', 'b': '1E5h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'E2', 'b': '2E5h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {'a': 'E1h', 'b': '1E5h', 'terms': [{'corepresentation': 'E2', 'multiplicity': 1}]},
            {'a': 'E1h', 'b': '2E5h', 'terms': [{'corepresentation': 'E2', 'multiplicity': 1}]},
            {
                'a': 'E3h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E2', 'multiplicity': 1}
                ]
            },
            {'a': 'E3h', 'b': '1E5h', 'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]},
            {'a': 'E3h', 'b': '2E5h', 'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]},
            {
                'a': '1E5h',
                'b': '1E5h',
                'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
            },
            {
                'a': '1E5h',
                'b': '2E5h',
                'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]
            },
            {
                'a': '2E5h',
                'b': '2E5h',
                'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D5h#',
        'H': 'double/2C5v#',
        'abstract_type': '(Z_10 x Z_2) : Z_2',
        'centralizer': {'normalizer_index': 20, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D5h-C5v#',
        'gap_smallgroup_id': [40, 8],
        'hermann_mauguin': "^d-10'm2'",
        'magnetic_type': 'III',
        'node': 'n10',
        'normalizer': {'index': 4, 'symbol': "2D_10h1'"},
        'symbol': '2D_5h(C_5v)',
        'symmetry_number': 'rotation/D5h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                    'degree': 10
                },
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 3}],
                    'degree': 12
                }
            ],
            'real_form': 'split',
            'relation': {
                'degree': 24,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(1,1)},
                    {'exponents': [6, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2C5v#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 10
                        }
                    ],
                    'irrep': 'A2',
                    'module': 'double/2C5v#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 5
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 7
                        }
                    ],
                    'irrep': '1E5h',
                    'module': 'double/2C5v#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 5
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 7
                        }
                    ],
                    'irrep': '2E5h',
                    'module': 'double/2C5v#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': {'irreps': 'double/2C5v#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D5h-C5v#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D5h-C5v#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D5h-C5v.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'E1p', 'multiplicity': 1},
                        {'irrep': 'A1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 2]},
                    'electric-toroidal': {'count': [1, 0, 2, 0, 2]},
                    'magnetic': {'count': [0, 2, 0, 2, 1]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 5], 'numerator': [1, 1, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 5], 'numerator': [1, 0, 1, 0, 0, 1, 1]},
                    'magnetic': {'denominator': [2, 5], 'numerator': [0, 2, 0, 0, 1, 1]},
                    'magnetic-toroidal': {'denominator': [2, 5], 'numerator': [0, 1, 1, 0, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E3h',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'E2p', 'multiplicity': 1},
                        {'irrep': 'A1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'electric': [2], 'electric-toroidal': [0, 2], 'magnetic': [1, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 1, 2]},
                    'electric-toroidal': {'count': [1, 0, 1, 1, 2]},
                    'magnetic': {'count': [0, 1, 1, 2, 1]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 2, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 5], 'numerator': [1, 0, 1, 1, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 5], 'numerator': [1, 0, 0, 1, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 5], 'numerator': [0, 1, 1, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 5], 'numerator': [0, 1, 0, 1, 1, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E5h',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 5], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 5], 'numerator': [0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 5], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 5], 'numerator': [0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E5h',
                'operators': {'terms': [{'irrep': 'A1p', 'multiplicity': 1}]},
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
                    'magnetic-toroidal': {'count': [0, 1, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [2, 5], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 5], 'numerator': [0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 5], 'numerator': [0, 0, 0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 5], 'numerator': [0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 1},
                        {'irrep': 'E1p', 'multiplicity': 1},
                        {'irrep': 'A1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [1],
                        'electric-toroidal': [0, 2],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 1, 1, 1, 2]},
                    'electric-toroidal': {'count': [1, 0, 2, 0, 2]},
                    'magnetic': {'count': [0, 2, 0, 2, 1]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 5], 'numerator': [1, 1, 0, 0, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 5], 'numerator': [1, 0, 1, 0, 0, 1, 1]},
                    'magnetic': {'denominator': [2, 5], 'numerator': [0, 2, 0, 0, 1, 1]},
                    'magnetic-toroidal': {'denominator': [2, 5], 'numerator': [0, 1, 1, 0, 0, 2]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1p', 'multiplicity': 2},
                        {'irrep': 'E1p', 'multiplicity': 2},
                        {'irrep': 'E2p', 'multiplicity': 2},
                        {'irrep': 'A1pp', 'multiplicity': 2},
                        {'irrep': 'E1pp', 'multiplicity': 1},
                        {'irrep': 'E2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 2, 5, 5, 8]},
                    'electric-toroidal': {'count': [2, 1, 5, 4, 8]},
                    'magnetic': {'count': [0, 4, 3, 7, 6]},
                    'magnetic-toroidal': {'count': [0, 3, 3, 6, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 5], 'numerator': [2, 2, 3, 3, 3, 1, 2]},
                    'electric-toroidal': {'denominator': [2, 5], 'numerator': [2, 1, 3, 3, 3, 2, 2]},
                    'magnetic': {'denominator': [2, 5], 'numerator': [0, 4, 3, 3, 3, 3]},
                    'magnetic-toroidal': {'denominator': [2, 5], 'numerator': [0, 3, 3, 3, 3, 4]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1h',
            'terms': [
                {'irrep': 'A1p', 'multiplicity': 1},
                {'irrep': 'E1p', 'multiplicity': 1},
                {'irrep': 'A1pp', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E3h',
            'terms': [
                {'irrep': 'A1p', 'multiplicity': 1},
                {'irrep': 'E2p', 'multiplicity': 1},
                {'irrep': 'A1pp', 'multiplicity': 1}
            ]
        }
    ],
    'monomorphism': {'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 30, 31, 32, 33, 35, 34, 36, 37, 39, 38]},
    'representative': 10,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C5', 'elements': [2, 4], 'sign': 1},
        {'class': 'bC5', 'elements': [3, 5], 'sign': 1},
        {'class': 'C52', 'elements': [6, 8], 'sign': 1},
        {'class': 'bC52', 'elements': [7, 9], 'sign': 1},
        {'class': 'C2', 'elements': [10, 11, 12, 13, 14, 15, 16, 17, 18, 19], 'sign': -1},
        {'class': 'sh', 'elements': [20, 21], 'sign': -1},
        {'class': 'S5', 'elements': [22, 24], 'sign': -1},
        {'class': 'bS5', 'elements': [23, 25], 'sign': -1},
        {'class': 'S53', 'elements': [26, 28], 'sign': -1},
        {'class': 'bS53', 'elements': [27, 29], 'sign': -1},
        {'class': 'sv', 'elements': [30, 31, 32, 33, 34, 35, 36, 37, 38, 39], 'sign': 1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D5h#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 's', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 's', 'twoMs': 1}],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1p'
                    }
                ],
                'shell': 's'
            },
            {
                'functions': ['p_x', 'p_y', 'p_z'],
                'l': 1,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E9h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E7h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_x', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_x', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E1p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E9h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2pp'
                    }
                ],
                'shell': 'p'
            },
            {
                'functions': ['d_z2', 'd_x2-y2', 'd_xy', 'd_yz', 'd_zx'],
                'l': 2,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_z2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_z2', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A1p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E5h',
                                'dim': 1,
                                'from': {'irrep': 'E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E5h',
                                'dim': 1,
                                'from': {'irrep': 'E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1},
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E2p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E1h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_yz', 'twoMs': -1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_yz', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E1pp'
                    }
                ],
                'shell': 'd'
            },
            {
                'functions': ['f_z3', 'f_xz2', 'f_yz2', 'f_z(x2-y2)', 'f_xyz', 'f_x(x2-3y2)', 'f_y(3x2-y2)'],
                'l': 3,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E9h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E7h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xz2', 'twoMs': -1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xz2', 'twoMs': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E1p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E3h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E5h',
                                'dim': 1,
                                'from': {'irrep': 'E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E5h',
                                'dim': 1,
                                'from': {'irrep': 'E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E2p'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E1h',
                                'dim': 2,
                                'from': {'irrep': 'E9h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_z3', 'twoMs': 1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'A2pp'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': 'E3h',
                                'dim': 2,
                                'from': {'irrep': 'E7h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E5h',
                                'dim': 1,
                                'from': {'irrep': 'E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1},
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E5h',
                                'dim': 1,
                                'from': {'irrep': 'E5h', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            },
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            },
                                            {'e': (Rational(2,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1},
                                            {'e': (Rational(-2,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'E2pp'
                    }
                ],
                'shell': 'f'
            }
        ]
    },
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E1h',
            'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                }
            ],
            'irrep': 'E3h',
            'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': '1E5h',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}
                            ]
                        }
                    ]
                },
                {
                    'N': Rational(2,1),
                    'copy': 1,
                    'corepresentation': '2E5h',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E5h',
            'terms': [
                {'corepresentation': '1E5h', 'multiplicity': 1},
                {'corepresentation': '2E5h', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E3h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E7h',
            'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1h',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E9h',
            'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 79,
            'blocks': [
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 2},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -19}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E1h', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -21}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 21}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 1},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E1h',
                    'dim': 2,
                    'from': {'irrep': 'E9h', 'kappa': 2},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 11}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E3h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -17}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 1},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': 'E3h',
                    'dim': 2,
                    'from': {'irrep': 'E7h', 'kappa': 2},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 13}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E5h',
                    'dim': 1,
                    'from': {'irrep': 'E5h', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}
                            ],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D5h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'1E5h': 0, '2E5h': 0, 'E1h': 1, 'E3h': 0},
            {'1E5h': 0, '2E5h': 0, 'E1h': 1, 'E3h': 1},
            {'1E5h': 1, '2E5h': 1, 'E1h': 1, 'E3h': 1},
            {'1E5h': 1, '2E5h': 1, 'E1h': 1, 'E3h': 2},
            {'1E5h': 1, '2E5h': 1, 'E1h': 2, 'E3h': 2},
            {'1E5h': 1, '2E5h': 1, 'E1h': 3, 'E3h': 2},
            {'1E5h': 1, '2E5h': 1, 'E1h': 3, 'E3h': 3}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E5h': 0, '2E5h': 0, 'E1h': 1, 'E3h': 0},
            {'1E5h': 0, '2E5h': 0, 'E1h': 1, 'E3h': 1},
            {'1E5h': 1, '2E5h': 1, 'E1h': 1, 'E3h': 1},
            {'1E5h': 1, '2E5h': 1, 'E1h': 1, 'E3h': 2},
            {'1E5h': 1, '2E5h': 1, 'E1h': 2, 'E3h': 2},
            {'1E5h': 1, '2E5h': 1, 'E1h': 3, 'E3h': 2},
            {'1E5h': 1, '2E5h': 1, 'E1h': 3, 'E3h': 3}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D5h-C5v#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n15',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n04',
                'class_size': 10,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n04',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n13',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n13',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n04',
                'class_size': 5,
                'covers': ['n01', 'n02'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n08',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01', 'n03'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n06',
                'class_size': 5,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n08',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 5,
                'record': 'double/C5#',
                'symbol': 'C_5'
            },
            {
                'centralizer': 'n01',
                'class_size': 5,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n08',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n01', 'n07'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n15',
                'order': 10,
                'record': 'double/2C5#',
                'symbol': '2C_5'
            },
            {
                'centralizer': 'n01',
                'class_size': 2,
                'covers': ['n02', 'n07'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n12',
                'order': 10,
                'record': 'magnetic-double/D5-C5#',
                'symbol': 'D_5(C_5)'
            },
            {
                'centralizer': 'n13',
                'class_size': 2,
                'covers': ['n03', 'n07'],
                'id': 'n11',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n13',
                'order': 10,
                'record': 'magnetic-double/C5h-C5#',
                'symbol': 'C_5h(C_5)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n04', 'n09', 'n10'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 20,
                'record': 'magnetic-double/2D5-C5#',
                'symbol': '2D_5(C_5)'
            },
            {
                'centralizer': 'n13',
                'class_size': 1,
                'covers': ['n05', 'n09', 'n11'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n15',
                'order': 20,
                'record': 'magnetic-double/2C5h-C5#',
                'symbol': '2C_5h(C_5)'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n06', 'n09'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 20,
                'record': 'double/2C5v#',
                'symbol': '2C_5v'
            },
            {
                'centralizer': 'n01',
                'class_size': 1,
                'covers': ['n08', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n15',
                'order': 40,
                'record': 'magnetic-double/2D5h-C5v#',
                'symbol': '2D_5h(C_5v)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E1', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E3h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E2', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E5h',
            'symmetrized_cube': [{'corepresentation': '2E5h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E5h',
            'symmetrized_cube': [{'corepresentation': '1E5h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C5v#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D5h-C5v#/corepresentations',
    'vector_products': 'magnetic/D5h-C5v#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 7, '1,3': 3, '2,1': 5, '2,2': 7, '3,1': 3},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 5, '2,1': 7, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 9, '2,1': 7, '2,2': 7, '3,1': 9},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 7, '2,1': 3, '2,2': 7, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 5], 'numerator': [1, 2, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 5], 'numerator': [1, 1, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 1, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 6, '2,1': 2, '2,2': 11, '3,1': 6},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 11, '3,1': 8},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 6, '2,1': 4, '2,2': 11, '3,1': 6},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 2, '1,3': 4, '2,1': 5, '2,2': 11, '3,1': 4},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3h',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 5], 'numerator': [1, 0, 1]},
                'polar_even': {'denominator': [2, 2, 5], 'numerator': [1, 0, 1, 1, 0, 0, 1]},
                'polar_odd': {'denominator': [1, 2, 10], 'numerator': [1, 0, 1, 0, 0, 1, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E5h',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 5], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 5], 'numerator': [1]},
                'polar_odd': {'denominator': [1, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 4, '2,1': 0, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 3, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E5h',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 5], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 5], 'numerator': [1]},
                'polar_odd': {'denominator': [1, 2, 10], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 7, '1,3': 3, '2,1': 5, '2,2': 7, '3,1': 3},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 5, '2,1': 7, '2,2': 7, '3,1': 5},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 3, '1,3': 9, '2,1': 7, '2,2': 7, '3,1': 9},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 7, '2,1': 3, '2,2': 7, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 5], 'numerator': [1, 2, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 5], 'numerator': [1, 1, 0, 0, 1, 0, 1]},
                'polar_odd': {'denominator': [1, 2, 10], 'numerator': [1, 0, 0, 0, 1, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 6, '1,2': 18, '1,3': 21, '2,1': 14, '2,2': 32, '3,1': 21},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 8, '1,2': 18, '1,3': 25, '2,1': 18, '2,2': 32, '3,1': 25},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 15, '1,3': 27, '2,1': 18, '2,2': 32, '3,1': 27},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 14, '1,3': 23, '2,1': 15, '2,2': 32, '3,1': 23},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 10], 'numerator': [2, 1, 3, 3, 3, 4, 4, 3, 3, 3, 1, 2]},
                'axial_odd': {'denominator': [1, 1, 5], 'numerator': [2, 0, 1, 1]},
                'polar_even': {'denominator': [2, 2, 5], 'numerator': [2, 2, 3, 3, 3, 1, 2]},
                'polar_odd': {'denominator': [1, 2, 10], 'numerator': [2, 1, 2, 1, 2, 2, 2, 1, 2, 1]}
            }
        }
    ]
}
