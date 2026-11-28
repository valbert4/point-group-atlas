# 2O-1p (2O1'): data/json/2O-1p.json as a Python dict of SymPy values.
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
            'class': 'C4',
            'element_order': 8,
            'inverse_class': 'bC4',
            'power_map': 'C23'
        },
        {
            'ambivalent': False,
            'class': 'bC4',
            'element_order': 8,
            'inverse_class': 'C4',
            'power_map': 'C23'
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
            'class': 'C23',
            'element_order': 2,
            'inverse_class': 'C23',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'C26',
            'element_order': 2,
            'inverse_class': 'C26',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'E', 'T1', 'T2', 'E1h', 'E5h', 'G3h'],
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
                        'pointer': 'double/2O#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'G3h',
                'couplings': [
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'G3h',
                'couplings': [
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E',
                'b': 'G3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/8/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/8/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/9/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/10/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1',
                'b': 'G3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/11/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'parent_twoJ': 3,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/11/couplings/2',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'G3h',
                        'kappa': 2,
                        'parent_twoJ': 5,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/11/couplings/3',
                        'separation': 'su2-parent'
                    }
                ]
            },
            {
                'a': 'T2',
                'b': 'E1h',
                'couplings': [
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/12/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/13/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2',
                'b': 'G3h',
                'couplings': [
                    {
                        'c': 'E1h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E5h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/14/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'G3h',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/14/couplings/2',
                        'separation': 'crossing-symmetric'
                    },
                    {
                        'c': 'G3h',
                        'kappa': 2,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/14/couplings/3',
                        'separation': 'crossing-antisymmetric'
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
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/15/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/16/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1h',
                'b': 'G3h',
                'couplings': [
                    {
                        'c': 'E',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/17/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/17/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/18/couplings/1',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E5h',
                'b': 'G3h',
                'couplings': [
                    {
                        'c': 'E',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/19/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/19/couplings/2',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'G3h',
                'b': 'G3h',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2O#/clebsch_gordan/products/20/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'E',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/20/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'T1',
                        'kappa': 1,
                        'parent_twoJ': 2,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/20/couplings/3',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'T1',
                        'kappa': 2,
                        'parent_twoJ': 6,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/20/couplings/4',
                        'separation': 'su2-parent'
                    },
                    {
                        'c': 'T2',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/20/couplings/5',
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'c': 'T2',
                        'kappa': 2,
                        'phase': 'i',
                        'pointer': 'double/2O#/clebsch_gordan/products/20/couplings/6',
                        'separation': 'exchange-antisymmetric'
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                Rational(1,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(4,1),
                Rational(-4,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-1,1),
                Rational(1,1),
                Rational(0,1),
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['bE'], ['C4'], ['bC4'], ['C3'], ['bC3'], ['C23'], ['C26']],
        'rows': [['E1h'], ['E5h'], ['G3h']]
    },
    'corepresentations': [
        {
            'N': 'double/2O#/clebsch_gordan/products/15/couplings/0',
            'case': 'a',
            'irrep': 'E1h'
        },
        {
            'N': 'double/2O#/clebsch_gordan/products/18/couplings/0',
            'case': 'a',
            'irrep': 'E5h'
        },
        {
            'N': 'double/2O#/clebsch_gordan/products/20/couplings/0',
            'case': 'a',
            'irrep': 'G3h'
        }
    ],
    'fusion': {
        'corepresentations': ['A1', 'A2', 'E', 'T1', 'T2', 'E1h', 'E5h', 'G3h'],
        'products': [
            {'a': 'A1', 'b': 'E1h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E5h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'G3h', 'terms': [{'corepresentation': 'G3h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E1h', 'terms': [{'corepresentation': 'E5h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E5h', 'terms': [{'corepresentation': 'E1h', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'G3h', 'terms': [{'corepresentation': 'G3h', 'multiplicity': 1}]},
            {'a': 'E', 'b': 'E1h', 'terms': [{'corepresentation': 'G3h', 'multiplicity': 1}]},
            {'a': 'E', 'b': 'E5h', 'terms': [{'corepresentation': 'G3h', 'multiplicity': 1}]},
            {
                'a': 'E',
                'b': 'G3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'G3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'G3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'G3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T1',
                'b': 'G3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'G3h', 'multiplicity': 2}
                ]
            },
            {
                'a': 'T2',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'G3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'G3h', 'multiplicity': 1}
                ]
            },
            {
                'a': 'T2',
                'b': 'G3h',
                'terms': [
                    {'corepresentation': 'E1h', 'multiplicity': 1},
                    {'corepresentation': 'E5h', 'multiplicity': 1},
                    {'corepresentation': 'G3h', 'multiplicity': 2}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E1h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'T1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'T2', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1h',
                'b': 'G3h',
                'terms': [
                    {'corepresentation': 'E', 'multiplicity': 1},
                    {'corepresentation': 'T1', 'multiplicity': 1},
                    {'corepresentation': 'T2', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'E5h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'T1', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E5h',
                'b': 'G3h',
                'terms': [
                    {'corepresentation': 'E', 'multiplicity': 1},
                    {'corepresentation': 'T1', 'multiplicity': 1},
                    {'corepresentation': 'T2', 'multiplicity': 1}
                ]
            },
            {
                'a': 'G3h',
                'b': 'G3h',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E', 'multiplicity': 1},
                    {'corepresentation': 'T1', 'multiplicity': 2},
                    {'corepresentation': 'T2', 'multiplicity': 2}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2O#',
        'abstract_type': '((Z_4 x Z_2) : Z_2) : Dih(6)',
        'centralizer': {'normalizer_index': 24, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/O-1p#',
        'gap_smallgroup_id': [96, 192],
        'hermann_mauguin': "^d4321'",
        'magnetic_type': 'II',
        'normalizer': {'index': 2, 'symbol': "2O_h1'"},
        'symbol': "2O1'"
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'subduction_corepresentations': {
        'g': [
            {'E1h': 1, 'E5h': 0, 'G3h': 0},
            {'E1h': 0, 'E5h': 0, 'G3h': 1},
            {'E1h': 0, 'E5h': 1, 'G3h': 1},
            {'E1h': 1, 'E5h': 1, 'G3h': 1},
            {'E1h': 1, 'E5h': 0, 'G3h': 2},
            {'E1h': 1, 'E5h': 1, 'G3h': 2},
            {'E1h': 1, 'E5h': 2, 'G3h': 2}
        ],
        'twoJ_max': 13,
        'u': [
            {'E1h': 1, 'E5h': 0, 'G3h': 0},
            {'E1h': 0, 'E5h': 0, 'G3h': 1},
            {'E1h': 0, 'E5h': 1, 'G3h': 1},
            {'E1h': 1, 'E5h': 1, 'G3h': 1},
            {'E1h': 1, 'E5h': 0, 'G3h': 2},
            {'E1h': 1, 'E5h': 1, 'G3h': 2},
            {'E1h': 1, 'E5h': 2, 'G3h': 2}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/O-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n38',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n38',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n38',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n38',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n26',
                'class_size': 6,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n26',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n17',
                'class_size': 12,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n17',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n23',
                'class_size': 4,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n33',
                'order': 3,
                'record': 'double/C3#',
                'symbol': 'C_3'
            },
            {
                'centralizer': 'n26',
                'class_size': 3,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n17',
                'class_size': 6,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n28',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n38',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n07',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n38',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n26',
                'class_size': 3,
                'covers': ['n01', 'n02'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n04',
                'normal': False,
                'normalizer': 'n34',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n17',
                'class_size': 6,
                'covers': ['n01', 'n03'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n05',
                'normal': False,
                'normalizer': 'n28',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n23',
                'class_size': 4,
                'covers': ['n01', 'n04'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n33',
                'order': 6,
                'record': 'double/2C3#',
                'symbol': '2C_3'
            },
            {
                'centralizer': 'n07',
                'class_size': 4,
                'covers': ['n03', 'n04'],
                'id': 'n11',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n33',
                'order': 6,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n07',
                'class_size': 4,
                'covers': ['n03', 'n04'],
                'id': 'n12',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n33',
                'order': 6,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': 'D_3(C_3)'
            },
            {
                'centralizer': 'n26',
                'class_size': 3,
                'covers': ['n05'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n34',
                'order': 8,
                'record': 'double/2C4#',
                'symbol': '2C_4'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n05'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n38',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n07',
                'class_size': 3,
                'covers': ['n05', 'n06'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n34',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n26',
                'class_size': 3,
                'covers': ['n05', 'n07', 'n08'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n34',
                'order': 8,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n17',
                'class_size': 6,
                'covers': ['n06', 'n07', 'n09'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n28',
                'order': 8,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n26',
                'class_size': 3,
                'covers': ['n05'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': False,
                'normalizer': 'n34',
                'order': 8,
                'record': 'magnetic-double/2C4-C2#',
                'symbol': '2C_4(C_2)'
            },
            {
                'centralizer': 'n07',
                'class_size': 3,
                'covers': ['n05', 'n08'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n34',
                'order': 8,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n07',
                'class_size': 3,
                'covers': ['n05', 'n09'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n34',
                'order': 8,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n07',
                'class_size': 6,
                'covers': ['n06', 'n08', 'n09'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n28',
                'order': 8,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n07',
                'class_size': 4,
                'covers': ['n06', 'n10'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': False,
                'normalizer': 'n33',
                'order': 12,
                'record': 'double/2D3#',
                'symbol': '2D_3'
            },
            {
                'centralizer': 'n23',
                'class_size': 4,
                'covers': ['n07', 'n10'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n17',
                'normal': False,
                'normalizer': 'n33',
                'order': 12,
                'record': 'magnetic-double/2C3-1p#',
                'symbol': "2C_31'"
            },
            {
                'centralizer': 'n07',
                'class_size': 4,
                'covers': ['n09', 'n10', 'n11', 'n12'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n18',
                'normal': False,
                'normalizer': 'n33',
                'order': 12,
                'record': 'magnetic-double/2D3-C3#',
                'symbol': '2D_3(C_3)'
            },
            {
                'centralizer': 'n07',
                'class_size': 3,
                'covers': ['n13', 'n14', 'n15'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': False,
                'normalizer': 'n34',
                'order': 16,
                'record': 'double/2D4#',
                'symbol': '2D_4'
            },
            {
                'centralizer': 'n26',
                'class_size': 3,
                'covers': ['n13', 'n16', 'n18'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n20',
                'normal': False,
                'normalizer': 'n34',
                'order': 16,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': "2C_41'"
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n14', 'n16', 'n19'],
                'id': 'n27',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n38',
                'order': 16,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': "2D_21'"
            },
            {
                'centralizer': 'n07',
                'class_size': 3,
                'covers': ['n15', 'n16', 'n17', 'n20', 'n21'],
                'id': 'n28',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n22',
                'normal': False,
                'normalizer': 'n34',
                'order': 16,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': "2D_21'"
            },
            {
                'centralizer': 'n07',
                'class_size': 3,
                'covers': ['n13', 'n19', 'n20'],
                'id': 'n29',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n23',
                'normal': False,
                'normalizer': 'n34',
                'order': 16,
                'record': 'magnetic-double/2D4-C4#',
                'symbol': '2D_4(C_4)'
            },
            {
                'centralizer': 'n07',
                'class_size': 3,
                'covers': ['n14', 'n18', 'n20'],
                'id': 'n30',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n24',
                'normal': False,
                'normalizer': 'n34',
                'order': 16,
                'record': 'magnetic-double/2D4-D2#',
                'symbol': '2D_4(D_2)'
            },
            {
                'centralizer': 'n07',
                'class_size': 3,
                'covers': ['n15', 'n18', 'n19'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n25',
                'normal': False,
                'normalizer': 'n34',
                'order': 16,
                'record': 'magnetic-double/2D4-D2#',
                'symbol': '2D_4(D_2)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n10', 'n14'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n38',
                'order': 24,
                'record': 'double/2T#',
                'symbol': '2T'
            },
            {
                'centralizer': 'n07',
                'class_size': 4,
                'covers': ['n17', 'n22', 'n23', 'n24'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n27',
                'normal': False,
                'normalizer': 'n33',
                'order': 24,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': "2D_31'"
            },
            {
                'centralizer': 'n07',
                'class_size': 3,
                'covers': ['n25', 'n26', 'n27', 'n28', 'n29', 'n30', 'n31'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n28',
                'normal': False,
                'normalizer': 'n34',
                'order': 32,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': "2D_41'"
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n22', 'n25', 'n32'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n38',
                'order': 48,
                'record': 'double/2O#',
                'symbol': '2O'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n23', 'n27', 'n32'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n38',
                'order': 48,
                'record': {'reason': 'outside-the-catalogue', 'value': None},
                'symbol': "2T1'"
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n24', 'n30', 'n32'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n38',
                'order': 48,
                'record': 'magnetic-double/2O-T#',
                'symbol': '2O(T)'
            },
            {
                'centralizer': 'n07',
                'class_size': 1,
                'covers': ['n33', 'n34', 'n35', 'n36', 'n37'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n38',
                'order': 96,
                'record': 'magnetic-double/2O-1p#',
                'symbol': "2O1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E1h',
            'symmetrized_cube': [{'corepresentation': 'G3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'T1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'corepresentation': 'E5h',
            'symmetrized_cube': [{'corepresentation': 'G3h', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'T1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E', 'multiplicity': 1},
                {'corepresentation': 'T2', 'multiplicity': 1}
            ],
            'corepresentation': 'G3h',
            'symmetrized_cube': [
                {'corepresentation': 'E1h', 'multiplicity': 1},
                {'corepresentation': 'E5h', 'multiplicity': 1},
                {'corepresentation': 'G3h', 'multiplicity': 4}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'T1', 'multiplicity': 2},
                {'corepresentation': 'T2', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2O#/character_table/irreps',
    'vector_corepresentations': 'magnetic/O-1p#/corepresentations',
    'vector_products': 'magnetic/O-1p#/fusion'
}
