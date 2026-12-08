# 2D3h-1p (2D_3h1'): data/json/2D3h-1p.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
        {
            'ambivalent': False,
            'class': 'E',
            'element_order': 4,
            'inverse_class': 'bE',
            'power_map': 'bE'
        },
        {
            'ambivalent': False,
            'class': 'bE',
            'element_order': 4,
            'inverse_class': 'E',
            'power_map': 'bE'
        },
        {
            'ambivalent': False,
            'class': 'C3',
            'element_order': 12,
            'inverse_class': 'bC3',
            'power_map': 'C3'
        },
        {
            'ambivalent': False,
            'class': 'bC3',
            'element_order': 12,
            'inverse_class': 'C3',
            'power_map': 'C3'
        },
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
            'class': 'S3',
            'element_order': 6,
            'inverse_class': 'bS3',
            'power_map': 'bC3'
        },
        {
            'ambivalent': False,
            'class': 'bS3',
            'element_order': 6,
            'inverse_class': 'S3',
            'power_map': 'bC3'
        },
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A1p', 'A2p', 'E1p', 'A1pp', 'A2pp', 'E1pp', 'E1h', 'E3h', 'E5h'],
        'kind': 'table',
        'products': [
            {
                'a': 'A1p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/6/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/7/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1p',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/8/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/15/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/16/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/17/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/18/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/18/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/19/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/20/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/20/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/21/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A1pp',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/21/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/21/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/22/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'A1p',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2p',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/23/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E1pp',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D3h#/clebsch_gordan/products/23/couplings/2',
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
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1),
                (Rational(-2,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['bE'], ['C3'], ['bC3'], ['C2'], ['sh'], ['S3'], ['bS3'], ['sv']],
        'rows': [['E1h'], ['E3h'], ['E5h']]
    },
    'corepresentations': [
        {
            'N': 'double/2D3h#/clebsch_gordan/products/18/couplings/0',
            'case': 'a',
            'irrep': 'E1h'
        },
        {
            'N': 'double/2D3h#/clebsch_gordan/products/21/couplings/0',
            'case': 'a',
            'irrep': 'E3h'
        },
        {
            'N': 'double/2D3h#/clebsch_gordan/products/23/couplings/0',
            'case': 'a',
            'irrep': 'E5h'
        }
    ],
    'fusion': {
        'corepresentations': ['A1p', 'A2p', 'E1p', 'A1pp', 'A2pp', 'E1pp', 'E1h', 'E3h', 'E5h'],
        'products': [
            {'a': 'A1p', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A1p', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E3h', 'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]},
            {'a': 'A2p', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {
                'a': 'E1p',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1p',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'A1pp',
                'b': 'E1h',
                'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E3h',
                'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
            },
            {
                'a': 'A1pp',
                'b': 'E5h',
                'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E1h',
                'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E3h',
                'terms': [{'corepresentation': 'E3h', 'multiplicity': 1}]
            },
            {
                'a': 'A2pp',
                'b': 'E5h',
                'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]
            },
            {
                'a': 'E1pp',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1pp',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E3h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E3h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'A1pp', 'multiplicity': 1},
                    {'corepresentation': 'A2pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E3h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'A1p', 'multiplicity': 1},
                    {'corepresentation': 'A2p', 'multiplicity': 1},
                    {'corepresentation': 'E1pp', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D3h#',
        'abstract_type': '(Z_12 x Z_2) : Z_2',
        'centralizer': {'normalizer_index': 12, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D3h-1p#',
        'gap_smallgroup_id': [48, 37],
        'hermann_mauguin': "^d-6m21'",
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "2D_6h1'"},
        'symbol': "2D_3h1'",
        'symmetry_number': 'rotation/D3h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 12},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 14}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 28,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [1, 2, 0], 'value': Rational(-1,1)},
                    {'exponents': [7, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2D3h#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 2
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 12
                        }
                    ],
                    'irrep': 'A2p',
                    'module': 'double/2D3h#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 6
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 8
                        }
                    ],
                    'irrep': 'A1pp',
                    'module': 'double/2D3h#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 6},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 8}
                    ],
                    'irrep': 'A2pp',
                    'module': 'double/2D3h#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': 'double/2D3h#/invariants/molien',
        'two_vectors': 'magnetic/D3h-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D3h-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D3h-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 2, 1, 2, 3]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 2, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 3], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 3], 'numerator': [0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 3], 'numerator': [0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [2, 3], 'numerator': [0, 0, 1, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E3h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'A1pp', 'multiplicity': 1},
                        {'corepresentation': 'A2pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [0, 1, 2], 'magnetic-toroidal': [1]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [1, 1, 1, 3, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 0, 2, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 3], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 3], 'numerator': [0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 3], 'numerator': [1, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 3], 'numerator': [0, 1, 0, 1, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E5h',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 2, 1, 2, 3]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 2, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 3], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 3], 'numerator': [0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 3], 'numerator': [0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [2, 3], 'numerator': [0, 0, 1, 2]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'A1p', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1, 2], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 1, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 2, 1, 2, 3]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 2, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 3], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 3], 'numerator': [0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 3], 'numerator': [0, 2, 1]},
                    'magnetic-toroidal': {'denominator': [2, 3], 'numerator': [0, 0, 1, 2]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'A1p', 'multiplicity': 2},
                        {'corepresentation': 'E1p', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'A2p', 'multiplicity': 2},
                        {'corepresentation': 'E1p', 'multiplicity': 1},
                        {'corepresentation': 'A1pp', 'multiplicity': 1},
                        {'corepresentation': 'A2pp', 'multiplicity': 1},
                        {'corepresentation': 'E1pp', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 1, 4, 4, 5]},
                    'electric-toroidal': {'count': [0, 1, 2, 2, 5]},
                    'magnetic': {'count': [1, 4, 4, 7, 8]},
                    'magnetic-toroidal': {'count': [0, 2, 3, 6, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 3], 'numerator': [2, 1, 2, 1]},
                    'electric-toroidal': {'denominator': [2, 3], 'numerator': [0, 1, 2, 1, 2]},
                    'magnetic': {'denominator': [1, 6], 'numerator': [1, 3, 0, 3, 1, 2]},
                    'magnetic-toroidal': {'denominator': [1, 6], 'numerator': [0, 2, 1, 3, 0, 3, 1]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2D3h#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {'E1h': 1, 'E3h': 0, 'E5h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 0},
            {'E1h': 1, 'E3h': 1, 'E5h': 1},
            {'E1h': 1, 'E3h': 1, 'E5h': 2},
            {'E1h': 1, 'E3h': 2, 'E5h': 2},
            {'E1h': 2, 'E3h': 2, 'E5h': 2},
            {'E1h': 3, 'E3h': 2, 'E5h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'E1h': 0, 'E3h': 0, 'E5h': 1},
            {'E1h': 0, 'E3h': 1, 'E5h': 1},
            {'E1h': 1, 'E3h': 1, 'E5h': 1},
            {'E1h': 2, 'E3h': 1, 'E5h': 1},
            {'E1h': 2, 'E3h': 2, 'E5h': 1},
            {'E1h': 2, 'E3h': 2, 'E5h': 2},
            {'E1h': 2, 'E3h': 2, 'E5h': 3}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D3h-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n39',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n39',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n39',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n39',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n18',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n18',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n34',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n34',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n20',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n20',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n39',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n18',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n31',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n39',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n20',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n31',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n39',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n39',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n18',
                'class_size': 3,
                'covers': ['n01', 'n02'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n31',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n01', 'n03'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n39',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n20',
                'class_size': 3,
                'covers': ['n01', 'n04'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n31',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n01', 'n05'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n39',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n09',
                'class_size': 2,
                'covers': ['n02', 'n05'],
                'id': 'n14',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n33',
                'order': 6,
                'record': 'magnetic-double/D3-C3#',
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n34',
                'class_size': 2,
                'covers': ['n03', 'n05'],
                'id': 'n15',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': False,
                'normalizer': 'n34',
                'order': 6,
                'record': 'magnetic-double/C3h-C3#',
                'symbol': 'C_3h(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 2,
                'covers': ['n04', 'n05'],
                'id': 'n16',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n35',
                'order': 6,
                'record': 'magnetic-double/C3v-C3#',
                'symbol': 'C_3v(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n06', 'n07', 'n08'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n31',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n18',
                'class_size': 3,
                'covers': ['n06', 'n09', 'n10'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n31',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n07', 'n09', 'n11'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n39',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n20',
                'class_size': 3,
                'covers': ['n08', 'n09', 'n12'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n31',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n06', 'n11', 'n12'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n31',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n07', 'n10', 'n12'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n31',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n08', 'n10', 'n11'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n31',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n06', 'n13'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': True,
                'normalizer': 'n39',
                'order': 12,
                'record': 'double/2D3#',
                'symbol': '2D_3'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n07', 'n13'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': True,
                'normalizer': 'n39',
                'order': 12,
                'record': 'double/2C3h#',
                'symbol': '2C_3h'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n08', 'n13'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n18',
                'normal': True,
                'normalizer': 'n39',
                'order': 12,
                'record': 'double/2C3v#',
                'symbol': '2C_3v'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n09', 'n13'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n39',
                'order': 12,
                'record': 'magnetic-double/2C3-1p#',
                'symbol': "2C_31'"
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n10', 'n13', 'n14'],
                'id': 'n28',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n39',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n11', 'n13', 'n15'],
                'id': 'n29',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n39',
                'order': 12,
                'record': 'magnetic-double/2C3h-C3#',
                'symbol': '2C_3h(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n12', 'n13', 'n16'],
                'id': 'n30',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n39',
                'order': 12,
                'record': 'magnetic-double/2C3v-C3#',
                'symbol': '2C_3v(C_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 3,
                'covers': ['n17', 'n18', 'n19', 'n20', 'n21', 'n22', 'n23'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n31',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n17', 'n24', 'n25', 'n26'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n39',
                'order': 24,
                'record': 'double/2D3h#',
                'symbol': '2D_3h'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n18', 'n24', 'n27', 'n28'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n39',
                'order': 24,
                'record': 'magnetic-double/2D3-1p#',
                'symbol': "2D_31'"
            },
            {
                'centralizer': 'n34',
                'class_size': 1,
                'covers': ['n19', 'n25', 'n27', 'n29'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n39',
                'order': 24,
                'record': 'magnetic-double/2C3h-1p#',
                'symbol': "2C_3h1'"
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n20', 'n26', 'n27', 'n30'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n27',
                'normal': True,
                'normalizer': 'n39',
                'order': 24,
                'record': 'magnetic-double/2C3v-1p#',
                'symbol': "2C_3v1'"
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n21', 'n24', 'n29', 'n30'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n39',
                'order': 24,
                'record': 'magnetic-double/2D3h-D3#',
                'symbol': '2D_3h(D_3)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n22', 'n25', 'n28', 'n30'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n39',
                'order': 24,
                'record': 'magnetic-double/2D3h-C3h#',
                'symbol': '2D_3h(C_3h)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n23', 'n26', 'n28', 'n29'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n39',
                'order': 24,
                'record': 'magnetic-double/2D3h-C3v#',
                'symbol': '2D_3h(C_3v)'
            },
            {
                'centralizer': 'n09',
                'class_size': 1,
                'covers': ['n31', 'n32', 'n33', 'n34', 'n35', 'n36', 'n37', 'n38'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n39',
                'order': 48,
                'record': 'magnetic-double/2D3h-1p#',
                'symbol': "2D_3h1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E3h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E1pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E3h',
            'symmetrized_cube': [{'corepresentation': 'E3h', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'A1pp', 'multiplicity': 1},
                {'corepresentation': 'A2pp', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1p', 'multiplicity': 1}],
            'corepresentation': 'E5h',
            'symmetrized_cube': [
                {'corepresentation': 'E3h', 'multiplicity': 1},
                {'corepresentation': 'E5h', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2p', 'multiplicity': 1},
                {'corepresentation': 'E1pp', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2D3h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D3h-1p#/corepresentations',
    'vector_products': 'magnetic/D3h-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 7, '1,3': 7, '2,1': 1, '2,2': 6, '3,1': 7},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 2, '2,1': 7, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 1, '1,3': 7, '2,1': 3, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1h',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 2, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 3], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 2, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 8, '2,1': 1, '2,2': 6, '3,1': 8},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 4, '2,1': 5, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 2, '2,1': 5, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 6, '2,1': 5, '2,2': 6, '3,1': 6},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E3h',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 1, 0, 2]},
                'polar_even': {'denominator': [2, 2, 3], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 1, 0, 1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 7, '1,3': 7, '2,1': 1, '2,2': 6, '3,1': 7},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 2, '2,1': 7, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 1, '1,3': 7, '2,1': 3, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E5h',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 2, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 3], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 2, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 7, '1,3': 7, '2,1': 1, '2,2': 6, '3,1': 7},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 7, '1,3': 4, '2,1': 7, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 3, '1,3': 2, '2,1': 7, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 1, '1,3': 7, '2,1': 3, '2,2': 6, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [1, 2, 0, 0, 0, 1]},
                'polar_even': {'denominator': [2, 2, 3], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 2, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 7, '1,2': 18, '1,3': 25, '2,1': 8, '2,2': 24, '3,1': 25},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 7, '1,2': 18, '1,3': 18, '2,1': 18, '2,2': 24, '3,1': 18},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 14, '1,3': 14, '2,1': 18, '2,2': 24, '3,1': 14},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 8, '1,3': 23, '2,1': 14, '2,2': 24, '3,1': 23},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [2, 1, 2, 1, 1, 2, 1, 2]},
                'axial_odd': {'denominator': [2, 2, 6], 'numerator': [2, 4, 2, 3, 1, 3, 1]},
                'polar_even': {'denominator': [2, 2, 3], 'numerator': [2, 1, 2, 1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [2, 2, 2, 4, 1, 3, 1, 1]}
            }
        }
    ]
}
