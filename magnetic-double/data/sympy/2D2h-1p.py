# 2D2h-1p (2D_2h1'): data/json/2D2h-1p.json as a Python dict of SymPy values.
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
            'ambivalent': True,
            'class': 'C2',
            'element_order': 2,
            'inverse_class': 'C2',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'C2p',
            'element_order': 2,
            'inverse_class': 'C2p',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'C2pp',
            'element_order': 2,
            'inverse_class': 'C2pp',
            'power_map': 'E'
        },
        {
            'ambivalent': False,
            'class': 'i',
            'element_order': 4,
            'inverse_class': 'bi',
            'power_map': 'bE'
        },
        {
            'ambivalent': False,
            'class': 'bi',
            'element_order': 4,
            'inverse_class': 'i',
            'power_map': 'bE'
        },
        {
            'ambivalent': True,
            'class': 'sh',
            'element_order': 2,
            'inverse_class': 'sh',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'sv',
            'element_order': 2,
            'inverse_class': 'sv',
            'power_map': 'E'
        },
        {
            'ambivalent': True,
            'class': 'sd',
            'element_order': 2,
            'inverse_class': 'sd',
            'power_map': 'E'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['Ag', 'B1g', 'B2g', 'B3g', 'Au', 'B1u', 'B2u', 'B3u', 'E1hg', 'E1hu'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B3g',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B3g',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B1u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B2u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B3u',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'E1hu',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B3u',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'E1hg',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/16/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/16/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B3g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/16/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/17/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/17/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B3u',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/17/couplings/3',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E1hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B1g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/18/couplings/1',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/18/couplings/2',
                        'separation': 'unique'
                    },
                    {
                        'c': 'B3g',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'double/2D2h#/clebsch_gordan/products/18/couplings/3',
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
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(0,1),
                Rational(0,1),
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['bE'], ['C2'], ['C2p'], ['C2pp'], ['i'], ['bi'], ['sh'], ['sv'], ['sd']],
        'rows': [['E1hg'], ['E1hu']]
    },
    'corepresentations': [
        {
            'N': 'double/2D2h#/clebsch_gordan/products/16/couplings/0',
            'case': 'a',
            'irrep': 'E1hg'
        },
        {
            'N': 'double/2D2h#/clebsch_gordan/products/18/couplings/0',
            'case': 'a',
            'irrep': 'E1hu'
        }
    ],
    'fusion': {
        'corepresentations': ['Ag', 'B1g', 'B2g', 'B3g', 'Au', 'B1u', 'B2u', 'B3u', 'E1hg', 'E1hu'],
        'products': [
            {
                'a': 'Ag',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B3g',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B3g',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B1u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B2u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'B3u',
                'b': 'E1hg',
                'terms': [{'corepresentation': 'E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'B3u',
                'b': 'E1hu',
                'terms': [{'corepresentation': 'E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'E1hg',
                'b': 'E1hg',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 1},
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'B3g', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hg',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 1},
                    {'corepresentation': 'B1u', 'multiplicity': 1},
                    {'corepresentation': 'B2u', 'multiplicity': 1},
                    {'corepresentation': 'B3u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'E1hu',
                'b': 'E1hu',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 1},
                    {'corepresentation': 'B1g', 'multiplicity': 1},
                    {'corepresentation': 'B2g', 'multiplicity': 1},
                    {'corepresentation': 'B3g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2D2h#',
        'abstract_type': 'Z_2 x ((Z_4 x Z_2) : Z_2)',
        'centralizer': {'normalizer_index': 24, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D2h-1p#',
        'gap_smallgroup_id': [32, 48],
        'hermann_mauguin': "^dmmm1'",
        'magnetic_type': 'II',
        'normalizer': {'index': 6, 'symbol': "2O_h1'"},
        'symbol': "2D_2h1'",
        'symmetry_number': 'rotation/D2h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 6}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 12,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(-1,1)},
                    {'exponents': [0, 3, 0], 'value': Rational(-4,1)},
                    {'exponents': [2, 1, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2D2h#/invariants/binary',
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
                            'degree': 4
                        }
                    ],
                    'irrep': 'B1g',
                    'module': 'double/2D2h#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                        {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4}
                    ],
                    'irrep': 'B2g',
                    'module': 'double/2D2h#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                            'degree': 2
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                            'degree': 4
                        }
                    ],
                    'irrep': 'B3g',
                    'module': 'double/2D2h#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': 'double/2D2h#/invariants/molien',
        'two_vectors': 'magnetic/D2h-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D2h-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D2h-1p.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1hg',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1},
                        {'corepresentation': 'B3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 3]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': True,
                'level': 'E1hu',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1},
                        {'corepresentation': 'B3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 3]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1},
                        {'corepresentation': 'B3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 3},
                        {'corepresentation': 'B1g', 'multiplicity': 1},
                        {'corepresentation': 'B2g', 'multiplicity': 1},
                        {'corepresentation': 'B3g', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': 'B1g', 'multiplicity': 3},
                        {'corepresentation': 'B2g', 'multiplicity': 3},
                        {'corepresentation': 'B3g', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 0, 9, 0, 15]},
                    'electric-toroidal': {'count': [0, 3, 0, 9, 0]},
                    'magnetic': {'count': [0, 9, 0, 19, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 11, 0, 21]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [3, 0, 3]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 3, 0, 3]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 9, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [1, 0, 9]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2D2h#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {'E1hg': 1, 'E1hu': 0},
            {'E1hg': 2, 'E1hu': 0},
            {'E1hg': 3, 'E1hu': 0},
            {'E1hg': 4, 'E1hu': 0},
            {'E1hg': 5, 'E1hu': 0},
            {'E1hg': 6, 'E1hu': 0},
            {'E1hg': 7, 'E1hu': 0}
        ],
        'twoJ_max': 13,
        'u': [
            {'E1hg': 0, 'E1hu': 1},
            {'E1hg': 0, 'E1hu': 2},
            {'E1hg': 0, 'E1hu': 3},
            {'E1hg': 0, 'E1hu': 4},
            {'E1hg': 0, 'E1hu': 5},
            {'E1hg': 0, 'E1hu': 6},
            {'E1hg': 0, 'E1hu': 7}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D2h-1p#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n81',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n81',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n81',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n81',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n81',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n81',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n81',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n81',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n68',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': False,
                'normalizer': 'n68',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n70',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': False,
                'normalizer': 'n70',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n72',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n72',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n68',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n68',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n72',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n08',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': False,
                'normalizer': 'n72',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n70',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n09',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': False,
                'normalizer': 'n70',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n81',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n16',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n81',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n17',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n01', 'n04'],
                'id': 'n18',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n01', 'n05'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n01', 'n06'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n81',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n01', 'n07'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n01', 'n08'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n01', 'n09'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': True,
                'normalizer': 'n81',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n68',
                'class_size': 2,
                'covers': ['n02', 'n04', 'n07'],
                'id': 'n25',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': False,
                'normalizer': 'n68',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n68',
                'class_size': 2,
                'covers': ['n03', 'n04', 'n07'],
                'id': 'n26',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': False,
                'normalizer': 'n68',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n70',
                'class_size': 2,
                'covers': ['n02', 'n05', 'n09'],
                'id': 'n27',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n70',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n70',
                'class_size': 2,
                'covers': ['n03', 'n05', 'n09'],
                'id': 'n28',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': False,
                'normalizer': 'n70',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n72',
                'class_size': 2,
                'covers': ['n02', 'n06', 'n08'],
                'id': 'n29',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': False,
                'normalizer': 'n72',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n72',
                'class_size': 2,
                'covers': ['n03', 'n06', 'n08'],
                'id': 'n30',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': False,
                'normalizer': 'n72',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n10', 'n11', 'n12'],
                'id': 'n31',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n16',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'double/2D2#',
                'symbol': '2D_2'
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n10', 'n13', 'n14'],
                'id': 'n32',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n17',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n10', 'n15', 'n16'],
                'id': 'n33',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n18',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n11', 'n13', 'n16'],
                'id': 'n34',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n19',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n11', 'n14', 'n15'],
                'id': 'n35',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n20',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n12', 'n13', 'n15'],
                'id': 'n36',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n21',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n12', 'n14', 'n16'],
                'id': 'n37',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n22',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'double/2C2v#',
                'symbol': '2C_2v'
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n10', 'n17', 'n18'],
                'id': 'n38',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n23',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n11', 'n17', 'n19'],
                'id': 'n39',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n24',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n12', 'n17', 'n20'],
                'id': 'n40',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n25',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2-1p#',
                'symbol': "2C_21'"
            },
            {
                'centralizer': 'n81',
                'class_size': 1,
                'covers': ['n13', 'n17', 'n21'],
                'id': 'n41',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n26',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2S2-1p#',
                'symbol': "2S_21'"
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n14', 'n17', 'n22'],
                'id': 'n42',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n27',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n15', 'n17', 'n23'],
                'id': 'n43',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n28',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n16', 'n17', 'n24'],
                'id': 'n44',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n29',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C1v-1p#',
                'symbol': "2C_1v1'"
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n10', 'n19', 'n20'],
                'id': 'n45',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n30',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n11', 'n18', 'n20'],
                'id': 'n46',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n31',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n12', 'n18', 'n19'],
                'id': 'n47',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n32',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n10', 'n21', 'n22'],
                'id': 'n48',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n33',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n13', 'n18', 'n22', 'n25', 'n26'],
                'id': 'n49',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n34',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n14', 'n18', 'n21'],
                'id': 'n50',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n35',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n10', 'n23', 'n24'],
                'id': 'n51',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n36',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n15', 'n18', 'n24'],
                'id': 'n52',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n37',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n16', 'n18', 'n23'],
                'id': 'n53',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n38',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n11', 'n21', 'n24'],
                'id': 'n54',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n39',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n13', 'n19', 'n24', 'n27', 'n28'],
                'id': 'n55',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n40',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n16', 'n19', 'n21'],
                'id': 'n56',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n41',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n11', 'n22', 'n23'],
                'id': 'n57',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n42',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n14', 'n19', 'n23'],
                'id': 'n58',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n43',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n15', 'n19', 'n22'],
                'id': 'n59',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n44',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n12', 'n21', 'n23'],
                'id': 'n60',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n45',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2h-C2#',
                'symbol': '2C_2h(C_2)'
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n13', 'n20', 'n23', 'n29', 'n30'],
                'id': 'n61',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n46',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n15', 'n20', 'n21'],
                'id': 'n62',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n47',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2h-C1v#',
                'symbol': '2C_2h(C_1v)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n12', 'n22', 'n24'],
                'id': 'n63',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n48',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n14', 'n20', 'n24'],
                'id': 'n64',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n49',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n16', 'n20', 'n22'],
                'id': 'n65',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n50',
                'normal': True,
                'normalizer': 'n81',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n31', 'n32', 'n33', 'n34', 'n35', 'n36', 'n37'],
                'id': 'n66',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n51',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'double/2D2h#',
                'symbol': '2D_2h'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n31', 'n38', 'n39', 'n40', 'n45', 'n46', 'n47'],
                'id': 'n67',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n52',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2D2-1p#',
                'symbol': "2D_21'"
            },
            {
                'centralizer': 'n68',
                'class_size': 1,
                'covers': ['n32', 'n38', 'n41', 'n42', 'n48', 'n49', 'n50'],
                'id': 'n68',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n53',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n33', 'n38', 'n43', 'n44', 'n51', 'n52', 'n53'],
                'id': 'n69',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n54',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n70',
                'class_size': 1,
                'covers': ['n34', 'n39', 'n41', 'n44', 'n54', 'n55', 'n56'],
                'id': 'n70',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n55',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n35', 'n39', 'n42', 'n43', 'n57', 'n58', 'n59'],
                'id': 'n71',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n56',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n72',
                'class_size': 1,
                'covers': ['n36', 'n40', 'n41', 'n43', 'n60', 'n61', 'n62'],
                'id': 'n72',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n57',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2C2h-1p#',
                'symbol': "2C_2h1'"
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n37', 'n40', 'n42', 'n44', 'n63', 'n64', 'n65'],
                'id': 'n73',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n58',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2C2v-1p#',
                'symbol': "2C_2v1'"
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n31', 'n48', 'n51', 'n54', 'n57', 'n60', 'n63'],
                'id': 'n74',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n59',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2D2h-D2#',
                'symbol': '2D_2h(D_2)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n32', 'n45', 'n51', 'n55', 'n58', 'n61', 'n64'],
                'id': 'n75',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n60',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n33', 'n45', 'n48', 'n56', 'n59', 'n62', 'n65'],
                'id': 'n76',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n61',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n34', 'n46', 'n49', 'n53', 'n57', 'n61', 'n65'],
                'id': 'n77',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n62',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n35', 'n46', 'n50', 'n52', 'n54', 'n62', 'n64'],
                'id': 'n78',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n63',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n36', 'n47', 'n49', 'n52', 'n55', 'n59', 'n63'],
                'id': 'n79',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n64',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n37', 'n47', 'n50', 'n53', 'n56', 'n58', 'n60'],
                'id': 'n80',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n65',
                'normal': True,
                'normalizer': 'n81',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2v#',
                'symbol': '2D_2h(C_2v)'
            },
            {
                'centralizer': 'n41',
                'class_size': 1,
                'covers': ['n66', 'n67', 'n68', 'n69', 'n70', 'n71', 'n72', 'n73', 'n74', 'n75', 'n76', 'n77', 'n78', 'n79', 'n80'],
                'id': 'n81',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n66',
                'normal': True,
                'normalizer': 'n81',
                'order': 32,
                'record': 'magnetic-double/2D2h-1p#',
                'symbol': "2D_2h1'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': 'E1hg',
            'symmetrized_cube': [{'corepresentation': 'E1hg', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'B1g', 'multiplicity': 1},
                {'corepresentation': 'B2g', 'multiplicity': 1},
                {'corepresentation': 'B3g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': 'E1hu',
            'symmetrized_cube': [{'corepresentation': 'E1hu', 'multiplicity': 2}],
            'symmetrized_square': [
                {'corepresentation': 'B1g', 'multiplicity': 1},
                {'corepresentation': 'B2g', 'multiplicity': 1},
                {'corepresentation': 'B3g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2D2h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D2h-1p#/corepresentations',
    'vector_products': 'magnetic/D2h-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 15, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 15, '1,3': 9, '2,1': 15, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 15, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 0, '1,3': 21, '2,1': 0, '2,2': 12, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 15, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 15, '1,3': 9, '2,1': 15, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 15, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 0, '1,3': 21, '2,1': 0, '2,2': 12, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 15, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 15, '1,3': 9, '2,1': 15, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 15, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 0, '1,3': 21, '2,1': 0, '2,2': 12, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [1, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 48, '1,3': 0, '2,1': 0, '2,2': 60, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 15, '1,2': 48, '1,3': 48, '2,1': 48, '2,2': 60, '3,1': 48},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 48, '2,2': 60, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 21, '1,2': 0, '1,3': 72, '2,1': 0, '2,2': 60, '3,1': 72},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [3, 0, 3]},
                'axial_odd': {'denominator': [2, 2, 2], 'numerator': [3, 9, 3, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [3, 0, 3]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [3, 0, 3]}
            }
        }
    ]
}
