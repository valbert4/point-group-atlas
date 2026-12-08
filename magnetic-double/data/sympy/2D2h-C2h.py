# 2D2h-C2h (2D_2h(C_2h)): data/json/2D2h-C2h.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
from sympy import I, Rational, S, exp, pi

o3md = {
    'antiunitary_classes': [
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
        'corepresentations': ['Ag', 'Bg', 'Au', 'Bu', '1E1hg', '2E1hg', '1E1hu', '2E1hu'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '2E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/12/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': '1E1hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': '2E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/14/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Bu',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/15/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/17/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E1hg',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/20/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/21/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hg',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': 'Bu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/22/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/23/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/24/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1hu',
                'b': '2E1hu',
                'couplings': [
                    {
                        'c': 'Bg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2C2h#/clebsch_gordan/products/25/couplings/0',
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
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
            ],
            [
                Rational(1,1),
                Rational(-1,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                Rational(-1,1),
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
            ]
        ],
        'classes': [['E'], ['bE'], ['C2'], ['bC2'], ['i'], ['bi'], ['sh'], ['bsh']],
        'rows': [['1E1hg'], ['2E1hg'], ['1E1hu'], ['2E1hu']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1hg'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E1hu'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E1hu'
        }
    ],
    'frame': 'magnetic/D2h-C2h#/frame',
    'fusion': {
        'corepresentations': ['Ag', 'Bg', 'Au', 'Bu', '1E1hg', '2E1hg', '1E1hu', '2E1hu'],
        'products': [
            {
                'a': 'Ag',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bg',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E1hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '2E1hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E1hg',
                'terms': [{'corepresentation': '2E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E1hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '1E1hu',
                'terms': [{'corepresentation': '2E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Bu',
                'b': '2E1hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E1hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E1hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E1hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E1hg',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
            },
            {
                'a': '2E1hg',
                'b': '2E1hu',
                'terms': [{'corepresentation': 'Bu', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '1E1hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            },
            {
                'a': '1E1hu',
                'b': '2E1hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
            },
            {
                'a': '2E1hu',
                'b': '2E1hu',
                'terms': [{'corepresentation': 'Bg', 'multiplicity': 1}]
            }
        ]
    },
    'group': {
        'G': 'double/2D2h#',
        'H': 'double/2C2h#',
        'abstract_type': 'Z_2 x Dih(8)',
        'centralizer': {'normalizer_index': 8, 'symbol': "2C_i1'"},
        'cover_of': 'magnetic/D2h-C2h#',
        'gap_smallgroup_id': [16, 11],
        'hermann_mauguin': "^dm'm'm",
        'magnetic_type': 'III',
        'node': 'n12',
        'normalizer': {'index': 4, 'symbol': "2D_4h1'"},
        'symbol': '2D_2h(C_2h)',
        'symmetry_number': 'rotation/D2h#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                {'components': [{'e': Rational(1,1), 'generator': 2}], 'degree': 4},
                {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 4}
            ],
            'real_form': 'split',
            'relation': {
                'degree': 8,
                'terms': [
                    {'exponents': [0, 1, 1], 'value': Rational(-1,1)},
                    {'exponents': [4, 0, 0], 'value': Rational(1,1)}
                ]
            },
            'ring': 'double/2C2h#/invariants/binary',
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
                            'degree': 2
                        }
                    ],
                    'irrep': 'Bg',
                    'module': 'double/2C2h#/invariants/binary/semi_invariants/0'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 1}],
                            'degree': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'generator': 2}],
                            'degree': 3
                        }
                    ],
                    'irrep': '1E1hg',
                    'module': 'double/2C2h#/invariants/binary/semi_invariants/1'
                },
                {
                    'case': 'a',
                    'generators': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 1}],
                            'degree': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'generator': 2}],
                            'degree': 3
                        }
                    ],
                    'irrep': '2E1hg',
                    'module': 'double/2C2h#/invariants/binary/semi_invariants/2'
                }
            ]
        },
        'molien': {'irreps': 'double/2C2h#/invariants/molien/irreps', 'levels': []},
        'two_vectors': 'magnetic/D2h-C2h#/invariants/two_vectors',
        'vector_pairs': 'magnetic/D2h-C2h#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2D2h-C2h.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E1hg',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E1hg',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E1hu',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E1hu',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 3]},
                    'electric-toroidal': {'count': [0, 0, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 2, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': False,
                'level': 'D(1/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 2},
                        {'irrep': 'B2g', 'multiplicity': 1},
                        {'irrep': 'B3g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 4,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 6, 0, 10]},
                    'electric-toroidal': {'count': [0, 2, 0, 6, 0]},
                    'magnetic': {'count': [0, 4, 0, 8, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 4, 0, 8]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [2, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 2, 0, 2]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 4]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 4]}
                }
            },
            {
                'dimension': 4,
                'kramers': False,
                'level': 'D(3/2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ag', 'multiplicity': 6},
                        {'irrep': 'B1g', 'multiplicity': 2},
                        {'irrep': 'B2g', 'multiplicity': 4},
                        {'irrep': 'B3g', 'multiplicity': 4}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 14,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [6, 0, 22, 0, 38]},
                    'electric-toroidal': {'count': [0, 10, 0, 26, 0]},
                    'magnetic': {'count': [0, 14, 0, 30, 0]},
                    'magnetic-toroidal': {'count': [2, 0, 18, 0, 34]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [6, 0, 10]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 10, 0, 6]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 14, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [2, 0, 14]}
                }
            }
        ]
    },
    'level_operators': [],
    'monomorphism': {'map': [0, 1, 2, 3, 8, 9, 10, 11]},
    'representative': 4,
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'bE', 'elements': [1], 'sign': 1},
        {'class': 'C2', 'elements': [2, 3], 'sign': 1},
        {'class': 'C2p', 'elements': [4, 5], 'sign': -1},
        {'class': 'C2pp', 'elements': [6, 7], 'sign': -1},
        {'class': 'i', 'elements': [8], 'sign': 1},
        {'class': 'bi', 'elements': [9], 'sign': 1},
        {'class': 'sh', 'elements': [10, 11], 'sign': 1},
        {'class': 'sv', 'elements': [12, 13], 'sign': -1},
        {'class': 'sd', 'elements': [14, 15], 'sign': -1}
    ],
    'spin_orbitals': {
        'form': 'LS',
        'from': 'double/2D2h#/spin_orbitals',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'levels': [
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 's', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 's', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Ag'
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
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_z', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_z', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B1u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_y', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_y', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'p_x', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'p_x', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B3u'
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
                                'corepresentation': '1E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_z2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_z2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'd_x2-y2',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Ag'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_xy', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_xy', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B1g'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_zx', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_zx', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2g'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'd_yz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hg',
                                'dim': 1,
                                'from': {'irrep': 'E1hg', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'd_yz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B3g'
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
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xyz', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xyz', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'Au'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_z3', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_z3', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_z(x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B1u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_yz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_yz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_y(3x2-y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B2u'
                    },
                    {
                        'copies': [
                            {
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'function': 'f_xz2', 'twoMs': -1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '1E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': -1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 1},
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'function': 'f_xz2', 'twoMs': 1}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'corepresentation': '2E1hu',
                                'dim': 1,
                                'from': {'irrep': 'E1hu', 'kappa': 2},
                                'kappa': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                                                'function': 'f_x(x2-3y2)',
                                                'twoMs': 1
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'orbital_id': 'B3u'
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
                    'corepresentation': '1E1hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E1hg',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E1hg',
            'terms': [
                {'corepresentation': '1E1hg', 'multiplicity': 1},
                {'corepresentation': '2E1hg', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E1hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'i': 2}]}
                    ]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E1hu',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'E1hu',
            'terms': [
                {'corepresentation': '1E1hu', 'multiplicity': 1},
                {'corepresentation': '2E1hu', 'multiplicity': 1}
            ]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'block_count': 132,
            'blocks': [
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 11,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 13,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 15,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 17,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 19,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': -19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '1E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 11},
                    'kappa': 11,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(3,8))), 'twoM': 21}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 1},
                    'kappa': 1,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 2},
                    'kappa': 2,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 3},
                    'kappa': 3,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 4},
                    'kappa': 4,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 5},
                    'kappa': 5,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 6},
                    'kappa': 6,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 11}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 7},
                    'kappa': 7,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -13}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 8},
                    'kappa': 8,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 15}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 9},
                    'kappa': 9,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -17}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 10},
                    'kappa': 10,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': 19}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'corepresentation': '2E1hg',
                    'dim': 1,
                    'from': {'irrep': 'E1hg', 'kappa': 11},
                    'kappa': 11,
                    'twoJ': 21,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,8))), 'twoM': -21}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'from': 'double/2D2h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'g': [
            {'1E1hg': 1, '1E1hu': 0, '2E1hg': 1, '2E1hu': 0},
            {'1E1hg': 2, '1E1hu': 0, '2E1hg': 2, '2E1hu': 0},
            {'1E1hg': 3, '1E1hu': 0, '2E1hg': 3, '2E1hu': 0},
            {'1E1hg': 4, '1E1hu': 0, '2E1hg': 4, '2E1hu': 0},
            {'1E1hg': 5, '1E1hu': 0, '2E1hg': 5, '2E1hu': 0},
            {'1E1hg': 6, '1E1hu': 0, '2E1hg': 6, '2E1hu': 0},
            {'1E1hg': 7, '1E1hu': 0, '2E1hg': 7, '2E1hu': 0}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1hg': 0, '1E1hu': 1, '2E1hg': 0, '2E1hu': 1},
            {'1E1hg': 0, '1E1hu': 2, '2E1hg': 0, '2E1hu': 2},
            {'1E1hg': 0, '1E1hu': 3, '2E1hg': 0, '2E1hu': 3},
            {'1E1hg': 0, '1E1hu': 4, '2E1hg': 0, '2E1hu': 4},
            {'1E1hg': 0, '1E1hu': 5, '2E1hg': 0, '2E1hu': 5},
            {'1E1hg': 0, '1E1hu': 6, '2E1hg': 0, '2E1hu': 6},
            {'1E1hg': 0, '1E1hu': 7, '2E1hg': 0, '2E1hu': 7}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/D2h-C2h#/subgroup_lattice',
        'nodes': [
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': [],
                'id': 'n00',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n26',
                'order': 1,
                'record': 'double/C1#',
                'symbol': 'C_1'
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n01',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n00',
                'normal': True,
                'normalizer': 'n26',
                'order': 2,
                'record': 'double/2C1#',
                'symbol': '2C_1'
            },
            {
                'centralizer': 'n22',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': False,
                'normalizer': 'n22',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n24',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': False,
                'normalizer': 'n24',
                'order': 2,
                'record': 'magnetic-double/C2-C1#',
                'symbol': 'C_2(C_1)'
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n04',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n26',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n05',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n26',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n24',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n06',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': False,
                'normalizer': 'n24',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n22',
                'class_size': 2,
                'covers': ['n00'],
                'id': 'n07',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': False,
                'normalizer': 'n22',
                'order': 2,
                'record': 'magnetic-double/C1v-C1#',
                'symbol': 'C_1v(C_1)'
            },
            {
                'centralizer': 'n20',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n26',
                'order': 4,
                'record': 'double/2C2#',
                'symbol': '2C_2'
            },
            {
                'centralizer': 'n22',
                'class_size': 1,
                'covers': ['n01', 'n02'],
                'id': 'n09',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n26',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n01', 'n03'],
                'id': 'n10',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n26',
                'order': 4,
                'record': 'magnetic-double/2C2-C1#',
                'symbol': '2C_2(C_1)'
            },
            {
                'centralizer': 'n26',
                'class_size': 1,
                'covers': ['n01', 'n04', 'n05'],
                'id': 'n11',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n26',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n20',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n05',
                'normal': True,
                'normalizer': 'n26',
                'order': 4,
                'record': 'double/2C1v#',
                'symbol': '2C_1v'
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n01', 'n06'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n26',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n22',
                'class_size': 1,
                'covers': ['n01', 'n07'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n26',
                'order': 4,
                'record': 'magnetic-double/2C1v-C1#',
                'symbol': '2C_1v(C_1)'
            },
            {
                'centralizer': 'n22',
                'class_size': 2,
                'covers': ['n02', 'n04', 'n07'],
                'id': 'n15',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n22',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n22',
                'class_size': 2,
                'covers': ['n02', 'n05', 'n07'],
                'id': 'n16',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': False,
                'normalizer': 'n22',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n24',
                'class_size': 2,
                'covers': ['n03', 'n04', 'n06'],
                'id': 'n17',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n24',
                'order': 4,
                'record': 'magnetic-double/C2h-S2#',
                'symbol': 'C_2h(S_2)'
            },
            {
                'centralizer': 'n24',
                'class_size': 2,
                'covers': ['n03', 'n05', 'n06'],
                'id': 'n18',
                'kind': 'section',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': False,
                'normalizer': 'n24',
                'order': 4,
                'record': 'magnetic-double/C2h-S2b#',
                'symbol': 'C_2h(S_2)b'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n08', 'n09', 'n10'],
                'id': 'n19',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n26',
                'order': 8,
                'record': 'magnetic-double/2D2-C2#',
                'symbol': '2D_2(C_2)'
            },
            {
                'centralizer': 'n20',
                'class_size': 1,
                'covers': ['n08', 'n11', 'n12'],
                'id': 'n20',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n26',
                'order': 8,
                'record': 'double/2C2h#',
                'symbol': '2C_2h'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n08', 'n13', 'n14'],
                'id': 'n21',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n10',
                'normal': True,
                'normalizer': 'n26',
                'order': 8,
                'record': 'magnetic-double/2C2v-C2#',
                'symbol': '2C_2v(C_2)'
            },
            {
                'centralizer': 'n22',
                'class_size': 1,
                'covers': ['n09', 'n11', 'n14', 'n15', 'n16'],
                'id': 'n22',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n11',
                'normal': True,
                'normalizer': 'n26',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n09', 'n12', 'n13'],
                'id': 'n23',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n12',
                'normal': True,
                'normalizer': 'n26',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n24',
                'class_size': 1,
                'covers': ['n10', 'n11', 'n13', 'n17', 'n18'],
                'id': 'n24',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n13',
                'normal': True,
                'normalizer': 'n26',
                'order': 8,
                'record': 'magnetic-double/2C2h-S2#',
                'symbol': '2C_2h(S_2)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n10', 'n12', 'n14'],
                'id': 'n25',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n14',
                'normal': True,
                'normalizer': 'n26',
                'order': 8,
                'record': 'magnetic-double/2C2v-C1v#',
                'symbol': '2C_2v(C_1v)'
            },
            {
                'centralizer': 'n11',
                'class_size': 1,
                'covers': ['n19', 'n20', 'n21', 'n22', 'n23', 'n24', 'n25'],
                'id': 'n26',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n15',
                'normal': True,
                'normalizer': 'n26',
                'order': 16,
                'record': 'magnetic-double/2D2h-C2h#',
                'symbol': '2D_2h(C_2h)'
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1hg',
            'symmetrized_cube': [{'corepresentation': '2E1hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1hg',
            'symmetrized_cube': [{'corepresentation': '1E1hg', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E1hu',
            'symmetrized_cube': [{'corepresentation': '2E1hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E1hu',
            'symmetrized_cube': [{'corepresentation': '1E1hu', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Bg', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'double/2C2h#/character_table/irreps',
    'vector_corepresentations': 'magnetic/D2h-C2h#/corepresentations',
    'vector_products': 'magnetic/D2h-C2h#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E1hg',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 5, '1,3': 0, '2,1': 0, '2,2': 12, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 5, '2,2': 12, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 7, '2,1': 0, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E1hu',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 20, '1,3': 0, '2,1': 0, '2,2': 40, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 10, '1,2': 20, '1,3': 32, '2,1': 20, '2,2': 40, '3,1': 32},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 20, '2,2': 40, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 8, '1,2': 0, '1,3': 28, '2,1': 0, '2,2': 40, '3,1': 28},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [2, 0, 2]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [2]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [2, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [2, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 76, '1,3': 0, '2,1': 0, '2,2': 152, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 38, '1,2': 76, '1,3': 124, '2,1': 76, '2,2': 152, '3,1': 124},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 76, '2,2': 152, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 34, '1,2': 0, '1,3': 116, '2,1': 0, '2,2': 152, '3,1': 116},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [6, 4, 6]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [6, 2]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [6, 0, 10]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [6, 0, 10]}
            }
        }
    ]
}
