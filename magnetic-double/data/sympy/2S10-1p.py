# 2S10-1p (2S_101'): data/json/2S10-1p.json as a Python dict of SymPy values.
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
            'class': 'C5',
            'element_order': 20,
            'inverse_class': 'bC54',
            'power_map': 'bC52'
        },
        {
            'ambivalent': False,
            'class': 'bC5',
            'element_order': 20,
            'inverse_class': 'C54',
            'power_map': 'bC52'
        },
        {
            'ambivalent': False,
            'class': 'C52',
            'element_order': 20,
            'inverse_class': 'bC53',
            'power_map': 'C54'
        },
        {
            'ambivalent': False,
            'class': 'bC52',
            'element_order': 20,
            'inverse_class': 'C53',
            'power_map': 'C54'
        },
        {
            'ambivalent': False,
            'class': 'C53',
            'element_order': 20,
            'inverse_class': 'bC52',
            'power_map': 'C5'
        },
        {
            'ambivalent': False,
            'class': 'bC53',
            'element_order': 20,
            'inverse_class': 'C52',
            'power_map': 'C5'
        },
        {
            'ambivalent': False,
            'class': 'C54',
            'element_order': 20,
            'inverse_class': 'bC5',
            'power_map': 'bC53'
        },
        {
            'ambivalent': False,
            'class': 'bC54',
            'element_order': 20,
            'inverse_class': 'C5',
            'power_map': 'bC53'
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
            'ambivalent': False,
            'class': 'S10',
            'element_order': 20,
            'inverse_class': 'bS109',
            'power_map': 'C5'
        },
        {
            'ambivalent': False,
            'class': 'bS10',
            'element_order': 20,
            'inverse_class': 'S109',
            'power_map': 'C5'
        },
        {
            'ambivalent': False,
            'class': 'S103',
            'element_order': 20,
            'inverse_class': 'bS107',
            'power_map': 'bC53'
        },
        {
            'ambivalent': False,
            'class': 'bS103',
            'element_order': 20,
            'inverse_class': 'S107',
            'power_map': 'bC53'
        },
        {
            'ambivalent': False,
            'class': 'S107',
            'element_order': 20,
            'inverse_class': 'bS103',
            'power_map': 'bC52'
        },
        {
            'ambivalent': False,
            'class': 'bS107',
            'element_order': 20,
            'inverse_class': 'S103',
            'power_map': 'bC52'
        },
        {
            'ambivalent': False,
            'class': 'S109',
            'element_order': 20,
            'inverse_class': 'bS10',
            'power_map': 'C54'
        },
        {
            'ambivalent': False,
            'class': 'bS109',
            'element_order': 20,
            'inverse_class': 'S10',
            'power_map': 'C54'
        }
    ],
    'clebsch_gordan': {
        'corepresentations': ['Ag', '1E1g', '1E2g', 'Au', '1E1u', '1E2u', 'A5hg', '1E1hg', '1E3hg', 'A5hu', '1E1hu', '1E3hu'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': 'A5hg',
                'couplings': [
                    {
                        'c': 'A5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': '1E1hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'A5hu',
                'couplings': [
                    {
                        'c': 'A5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'double/2S10#/clebsch_gordan/products/6/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/8/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': 'A5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hg',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/11/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': 'A5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': 'A5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hu',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/16/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': 'A5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/18/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': 'A5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': 'A5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/31/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': 'A5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': 'A5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/36/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2g',
                'b': '1E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'A5hg',
                'couplings': [
                    {
                        'c': 'A5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/50/couplings/0',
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
                        'pointer': 'double/2S10#/clebsch_gordan/products/51/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/53/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'A5hu',
                'couplings': [
                    {
                        'c': 'A5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/55/couplings/0',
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
                        'pointer': 'double/2S10#/clebsch_gordan/products/56/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/58/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': 'A5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hu',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/61/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'c': 'A5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/63/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': 'A5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hg',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E3hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/66/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'c': 'A5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/68/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': 'A5hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E1hg',
                'couplings': [
                    {
                        'c': 'A5hu',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/81/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hu',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': 'A5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E1hu',
                'couplings': [
                    {
                        'c': 'A5hg',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/86/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2u',
                'b': '1E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E3hg',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A5hg',
                'b': 'A5hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 3,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 4,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            },
            {
                'a': 'A5hg',
                'b': '1E1hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2g',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'A5hg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1g',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'A5hg',
                'b': 'A5hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 3,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 4,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'A5hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2u',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'A5hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E1hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/110/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/112/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': 'A5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2u',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'c': '1E1u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/115/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/117/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E3hg',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': 'A5hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2u',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/130/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E3hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Au',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2u',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A5hu',
                'b': 'A5hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}, {'e': Rational(1,1), 'i': 2, 'k': 2}]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 2}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 3,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric, row order'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 4,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            },
            {
                'a': 'A5hu',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2g',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': 'A5hu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E1g',
                        'kappa': 2,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 1}]}
                        ],
                        'separation': 'row order'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E1hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'c': '1E1g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/145/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': '1E2g',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'double/2S10#/clebsch_gordan/products/147/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3hu',
                'b': '1E3hu',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'Ag',
                        'kappa': 2,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'exchange-antisymmetric'
                    },
                    {
                        'N': Rational(1,1),
                        'c': '1E2g',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}
                        ],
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
                Rational(-2,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(-2,1),
                Rational(2,1),
                Rational(2,1),
                Rational(-2,1)
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(-2,1),
                Rational(2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5)))
            ],
            [
                Rational(2,1),
                Rational(-2,1),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                Rational(-2,1),
                Rational(2,1),
                (Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,5)) + Rational(-1,1)*exp(2*pi*I*Rational(3,5))),
                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(2,5)) + Rational(1,1)*exp(2*pi*I*Rational(3,5)))
            ]
        ],
        'classes': [
            ['E'],
            ['bE'],
            ['C5', 'C54'],
            ['bC5', 'bC54'],
            ['C52', 'C53'],
            ['bC52', 'bC53'],
            ['i'],
            ['bi'],
            ['S10', 'S109'],
            ['bS10', 'bS109'],
            ['S103', 'S107'],
            ['bS103', 'bS107']
        ],
        'rows': [
            ['A5hg', 'A5hg'],
            ['1E1hg', '2E1hg'],
            ['1E3hg', '2E3hg'],
            ['A5hu', 'A5hu'],
            ['1E1hu', '2E1hu'],
            ['1E3hu', '2E3hu']
        ]
    },
    'corepresentations': [
        {
            'N': 'double/2S10#/clebsch_gordan/products/100/couplings/0',
            'case': 'b',
            'irrep': 'A5hg'
        },
        {'case': 'c', 'irrep': '1E1hg', 'partner': '2E1hg'},
        {'case': 'c', 'irrep': '1E3hg', 'partner': '2E3hg'},
        {
            'N': 'double/2S10#/clebsch_gordan/products/140/couplings/0',
            'case': 'b',
            'irrep': 'A5hu'
        },
        {'case': 'c', 'irrep': '1E1hu', 'partner': '2E1hu'},
        {'case': 'c', 'irrep': '1E3hu', 'partner': '2E3hu'}
    ],
    'fusion': {
        'corepresentations': ['Ag', '1E1g', '1E2g', 'Au', '1E1u', '1E2u', 'A5hg', '1E1hg', '1E3hg', 'A5hu', '1E1hu', '1E3hu'],
        'products': [
            {
                'a': 'Ag',
                'b': 'A5hg',
                'terms': [{'corepresentation': 'A5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': 'A5hu',
                'terms': [{'corepresentation': 'A5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Ag',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': '1E1g',
                'b': 'A5hg',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 2}]
            },
            {
                'a': '1E1g',
                'b': '1E1hg',
                'terms': [
                    {'corepresentation': '1E1hg', 'multiplicity': 1},
                    {'corepresentation': '1E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1g',
                'b': '1E3hg',
                'terms': [
                    {'corepresentation': 'A5hg', 'multiplicity': 1},
                    {'corepresentation': '1E1hg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1g',
                'b': 'A5hu',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 2}]
            },
            {
                'a': '1E1g',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': '1E1hu', 'multiplicity': 1},
                    {'corepresentation': '1E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1g',
                'b': '1E3hu',
                'terms': [
                    {'corepresentation': 'A5hu', 'multiplicity': 1},
                    {'corepresentation': '1E1hu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2g',
                'b': 'A5hg',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 2}]
            },
            {
                'a': '1E2g',
                'b': '1E1hg',
                'terms': [
                    {'corepresentation': 'A5hg', 'multiplicity': 1},
                    {'corepresentation': '1E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2g',
                'b': '1E3hg',
                'terms': [
                    {'corepresentation': '1E1hg', 'multiplicity': 1},
                    {'corepresentation': '1E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2g',
                'b': 'A5hu',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 2}]
            },
            {
                'a': '1E2g',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': 'A5hu', 'multiplicity': 1},
                    {'corepresentation': '1E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2g',
                'b': '1E3hu',
                'terms': [
                    {'corepresentation': '1E1hu', 'multiplicity': 1},
                    {'corepresentation': '1E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': 'Au',
                'b': 'A5hg',
                'terms': [{'corepresentation': 'A5hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': 'A5hu',
                'terms': [{'corepresentation': 'A5hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 1}]
            },
            {
                'a': 'Au',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 1}]
            },
            {
                'a': '1E1u',
                'b': 'A5hg',
                'terms': [{'corepresentation': '1E3hu', 'multiplicity': 2}]
            },
            {
                'a': '1E1u',
                'b': '1E1hg',
                'terms': [
                    {'corepresentation': '1E1hu', 'multiplicity': 1},
                    {'corepresentation': '1E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1u',
                'b': '1E3hg',
                'terms': [
                    {'corepresentation': 'A5hu', 'multiplicity': 1},
                    {'corepresentation': '1E1hu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1u',
                'b': 'A5hu',
                'terms': [{'corepresentation': '1E3hg', 'multiplicity': 2}]
            },
            {
                'a': '1E1u',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': '1E1hg', 'multiplicity': 1},
                    {'corepresentation': '1E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1u',
                'b': '1E3hu',
                'terms': [
                    {'corepresentation': 'A5hg', 'multiplicity': 1},
                    {'corepresentation': '1E1hg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2u',
                'b': 'A5hg',
                'terms': [{'corepresentation': '1E1hu', 'multiplicity': 2}]
            },
            {
                'a': '1E2u',
                'b': '1E1hg',
                'terms': [
                    {'corepresentation': 'A5hu', 'multiplicity': 1},
                    {'corepresentation': '1E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2u',
                'b': '1E3hg',
                'terms': [
                    {'corepresentation': '1E1hu', 'multiplicity': 1},
                    {'corepresentation': '1E3hu', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2u',
                'b': 'A5hu',
                'terms': [{'corepresentation': '1E1hg', 'multiplicity': 2}]
            },
            {
                'a': '1E2u',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': 'A5hg', 'multiplicity': 1},
                    {'corepresentation': '1E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E2u',
                'b': '1E3hu',
                'terms': [
                    {'corepresentation': '1E1hg', 'multiplicity': 1},
                    {'corepresentation': '1E3hg', 'multiplicity': 1}
                ]
            },
            {
                'a': 'A5hg',
                'b': 'A5hg',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 4}]
            },
            {
                'a': 'A5hg',
                'b': '1E1hg',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 2}]
            },
            {
                'a': 'A5hg',
                'b': '1E3hg',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 2}]
            },
            {
                'a': 'A5hg',
                'b': 'A5hu',
                'terms': [{'corepresentation': 'Au', 'multiplicity': 4}]
            },
            {
                'a': 'A5hg',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 2}]
            },
            {
                'a': 'A5hg',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 2}]
            },
            {
                'a': '1E1hg',
                'b': '1E1hg',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E3hg',
                'terms': [
                    {'corepresentation': '1E1g', 'multiplicity': 1},
                    {'corepresentation': '1E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1hg',
                'b': 'A5hu',
                'terms': [{'corepresentation': '1E2u', 'multiplicity': 2}]
            },
            {
                'a': '1E1hg',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 2},
                    {'corepresentation': '1E1u', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1hg',
                'b': '1E3hu',
                'terms': [
                    {'corepresentation': '1E1u', 'multiplicity': 1},
                    {'corepresentation': '1E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E3hg',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3hg',
                'b': 'A5hu',
                'terms': [{'corepresentation': '1E1u', 'multiplicity': 2}]
            },
            {
                'a': '1E3hg',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': '1E1u', 'multiplicity': 1},
                    {'corepresentation': '1E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3hg',
                'b': '1E3hu',
                'terms': [
                    {'corepresentation': 'Au', 'multiplicity': 2},
                    {'corepresentation': '1E2u', 'multiplicity': 1}
                ]
            },
            {
                'a': 'A5hu',
                'b': 'A5hu',
                'terms': [{'corepresentation': 'Ag', 'multiplicity': 4}]
            },
            {
                'a': 'A5hu',
                'b': '1E1hu',
                'terms': [{'corepresentation': '1E2g', 'multiplicity': 2}]
            },
            {
                'a': 'A5hu',
                'b': '1E3hu',
                'terms': [{'corepresentation': '1E1g', 'multiplicity': 2}]
            },
            {
                'a': '1E1hu',
                'b': '1E1hu',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1E1g', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E1hu',
                'b': '1E3hu',
                'terms': [
                    {'corepresentation': '1E1g', 'multiplicity': 1},
                    {'corepresentation': '1E2g', 'multiplicity': 1}
                ]
            },
            {
                'a': '1E3hu',
                'b': '1E3hu',
                'terms': [
                    {'corepresentation': 'Ag', 'multiplicity': 2},
                    {'corepresentation': '1E2g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'double/2S10#',
        'abstract_type': 'Z_20 x Z_2',
        'centralizer': {'normalizer_index': 2, 'symbol': "2C_infh1'"},
        'cover_of': 'magnetic/S10-1p#',
        'gap_smallgroup_id': [40, 9],
        'hermann_mauguin': "^d-51'",
        'magnetic_type': 'II',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "2D_infh1'"},
        'symbol': "2S_101'",
        'symmetry_number': 'rotation/S10#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [
                {
                    'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 1}],
                    'degree': 2
                },
                {
                    'components': [{'e': Rational(1,1), 'generator': 2}, {'e': Rational(1,1), 'generator': 3}],
                    'degree': 10
                },
                {
                    'components': [{'generator': 2, 'q': [1, 1]}, {'generator': 3, 'q': [-1, 1]}],
                    'degree': 10,
                    'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                }
            ],
            'real_form': 'pointless',
            'relation': {
                'degree': 20,
                'terms': [
                    {'exponents': [0, 0, 2], 'value': Rational(1,1)},
                    {'exponents': [0, 2, 0], 'value': Rational(1,1)},
                    {'exponents': [10, 0, 0], 'value': Rational(4,1)}
                ]
            },
            'ring': 'double/2S10#/invariants/binary',
            'semi_invariants': [
                {
                    'case': 'c',
                    'irrep': '1E1g',
                    'module': 'double/2S10#/invariants/binary/semi_invariants/0',
                    'partner': '2E1g'
                },
                {
                    'case': 'c',
                    'irrep': '2E1g',
                    'module': 'double/2S10#/invariants/binary/semi_invariants/1',
                    'partner': '1E1g'
                },
                {
                    'case': 'c',
                    'irrep': '1E2g',
                    'module': 'double/2S10#/invariants/binary/semi_invariants/2',
                    'partner': '2E2g'
                },
                {
                    'case': 'c',
                    'irrep': '2E2g',
                    'module': 'double/2S10#/invariants/binary/semi_invariants/3',
                    'partner': '1E2g'
                },
                {
                    'case': 'b',
                    'irrep': 'A5hg',
                    'module': 'double/2S10#/invariants/binary/semi_invariants/4',
                    'pairs': [{'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 5}]
                },
                {
                    'case': 'c',
                    'irrep': '1E1hg',
                    'module': 'double/2S10#/invariants/binary/semi_invariants/5',
                    'partner': '2E1hg'
                },
                {
                    'case': 'c',
                    'irrep': '2E1hg',
                    'module': 'double/2S10#/invariants/binary/semi_invariants/6',
                    'partner': '1E1hg'
                },
                {
                    'case': 'c',
                    'irrep': '1E3hg',
                    'module': 'double/2S10#/invariants/binary/semi_invariants/7',
                    'partner': '2E3hg'
                },
                {
                    'case': 'c',
                    'irrep': '2E3hg',
                    'module': 'double/2S10#/invariants/binary/semi_invariants/8',
                    'partner': '1E3hg'
                }
            ]
        },
        'molien': 'double/2S10#/invariants/molien',
        'two_vectors': 'magnetic/S10-1p#/invariants/two_vectors',
        'vector_pairs': 'magnetic/S10-1p#/invariants/vector_pairs'
    },
    'level_couplings': {
        'file': 'data/level_couplings/2S10-1p.json.gz',
        'levels': [
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'A5hg',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 3}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [3, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 3, 0, 0, 0, 6, 0, 0, 0, 0, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [3, 0, 0, 0, 0, 0, 6, 0, 0, 0, 3]}
                }
            },
            {
                'blocks': ['1E1hg', '2E1hg'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E1hg',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1E1g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 3, 0, 0, 0, 4, 0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [1, 0, 2, 0, 2, 0, 4, 0, 0, 0, 3]}
                }
            },
            {
                'blocks': ['1E3hg', '2E3hg'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E3hg',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 5, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 4, 0, 2, 0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [1, 0, 2, 0, 2, 0, 2, 0, 4, 0, 1]}
                }
            },
            {
                'case': 'b',
                'dimension': 2,
                'kramers': True,
                'level': 'A5hu',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [{'corepresentation': 'Ag', 'multiplicity': 3}]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [3, 0, 3, 0, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 3, 0, 0, 0, 6, 0, 0, 0, 0, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [3, 0, 0, 0, 0, 0, 6, 0, 0, 0, 3]}
                }
            },
            {
                'blocks': ['1E1hu', '2E1hu'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E1hu',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1E1g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 3, 0, 0, 0, 4, 0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [1, 0, 2, 0, 2, 0, 4, 0, 0, 0, 3]}
                }
            },
            {
                'blocks': ['1E3hu', '2E3hu'],
                'case': 'c',
                'dimension': 2,
                'kramers': True,
                'level': '1E3hu',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 1, 0, 5, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 1, 0, 4, 0, 2, 0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [1, 0, 2, 0, 2, 0, 2, 0, 4, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'kramers': True,
                'level': 'D(1/2)',
                'operators': {
                    'even': [{'corepresentation': 'Ag', 'multiplicity': 1}],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 1},
                        {'corepresentation': '1E1g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'odd': 0},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'magnetic': [1], 'magnetic-toroidal': [0, 2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 1, 0, 1, 0]},
                    'magnetic': {'count': [0, 3, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 3, 0, 5]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 10], 'numerator': [0, 3, 0, 0, 0, 4, 0, 2, 0, 2, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 10], 'numerator': [1, 0, 2, 0, 2, 0, 4, 0, 0, 0, 3]}
                }
            },
            {
                'dimension': 4,
                'kramers': True,
                'level': 'D(3/2)',
                'operators': {
                    'even': [
                        {'corepresentation': 'Ag', 'multiplicity': 2},
                        {'corepresentation': '1E1g', 'multiplicity': 1},
                        {'corepresentation': '1E2g', 'multiplicity': 1}
                    ],
                    'odd': [
                        {'corepresentation': 'Ag', 'multiplicity': 2},
                        {'corepresentation': '1E1g', 'multiplicity': 2},
                        {'corepresentation': '1E2g', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 6, 0, 10]},
                    'electric-toroidal': {'count': [0, 4, 0, 8, 0]},
                    'magnetic': {'count': [0, 6, 0, 14, 0]},
                    'magnetic-toroidal': {'count': [2, 0, 10, 0, 18]}
                },
                'series': {
                    'electric': {'denominator': [2, 10], 'numerator': [2, 0, 4, 0, 4, 0, 6, 0, 4, 0, 4]},
                    'electric-toroidal': {'denominator': [2, 10], 'numerator': [0, 4, 0, 4, 0, 6, 0, 4, 0, 4, 0, 2]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 6, 0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [2, 0, 6]}
                }
            }
        ]
    },
    'schema': 'point-group-atlas/magnetic-double/group/1',
    'spin_orbitals': 'double/2S10#/spin_orbitals',
    'subduction_corepresentations': {
        'g': [
            {'1E1hg': 1, '1E1hu': 0, '1E3hg': 0, '1E3hu': 0, 'A5hg': 0, 'A5hu': 0},
            {'1E1hg': 1, '1E1hu': 0, '1E3hg': 1, '1E3hu': 0, 'A5hg': 0, 'A5hu': 0},
            {'1E1hg': 1, '1E1hu': 0, '1E3hg': 1, '1E3hu': 0, 'A5hg': 1, 'A5hu': 0},
            {'1E1hg': 1, '1E1hu': 0, '1E3hg': 2, '1E3hu': 0, 'A5hg': 1, 'A5hu': 0},
            {'1E1hg': 2, '1E1hu': 0, '1E3hg': 2, '1E3hu': 0, 'A5hg': 1, 'A5hu': 0},
            {'1E1hg': 3, '1E1hu': 0, '1E3hg': 2, '1E3hu': 0, 'A5hg': 1, 'A5hu': 0},
            {'1E1hg': 3, '1E1hu': 0, '1E3hg': 3, '1E3hu': 0, 'A5hg': 1, 'A5hu': 0}
        ],
        'twoJ_max': 13,
        'u': [
            {'1E1hg': 0, '1E1hu': 1, '1E3hg': 0, '1E3hu': 0, 'A5hg': 0, 'A5hu': 0},
            {'1E1hg': 0, '1E1hu': 1, '1E3hg': 0, '1E3hu': 1, 'A5hg': 0, 'A5hu': 0},
            {'1E1hg': 0, '1E1hu': 1, '1E3hg': 0, '1E3hu': 1, 'A5hg': 0, 'A5hu': 1},
            {'1E1hg': 0, '1E1hu': 1, '1E3hg': 0, '1E3hu': 2, 'A5hg': 0, 'A5hu': 1},
            {'1E1hg': 0, '1E1hu': 2, '1E3hg': 0, '1E3hu': 2, 'A5hg': 0, 'A5hu': 1},
            {'1E1hg': 0, '1E1hu': 3, '1E3hg': 0, '1E3hu': 2, 'A5hg': 0, 'A5hu': 1},
            {'1E1hg': 0, '1E1hu': 3, '1E3hg': 0, '1E3hu': 3, 'A5hg': 0, 'A5hu': 1}
        ]
    },
    'subgroup_lattice': {
        'lattice': 'magnetic/S10-1p#/subgroup_lattice',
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
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n02',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'double/S2#',
                'symbol': 'S_2'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n00'],
                'id': 'n03',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 2,
                'record': 'double/S2b#',
                'symbol': 'S_2b'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01', 'n02', 'n03'],
                'id': 'n04',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n01',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'double/2S2#',
                'symbol': '2S_2'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n05',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n02',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/2C1-1p#',
                'symbol': "2C_11'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n01'],
                'id': 'n06',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n03',
                'normal': True,
                'normalizer': 'n15',
                'order': 4,
                'record': 'magnetic-double/2S2-C1#',
                'symbol': '2S_2(C_1)'
            },
            {
                'centralizer': 'n15',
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
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n04', 'n05', 'n06'],
                'id': 'n08',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n04',
                'normal': True,
                'normalizer': 'n15',
                'order': 8,
                'record': 'magnetic-double/2S2-1p#',
                'symbol': "2S_21'"
            },
            {
                'centralizer': 'n15',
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
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n02', 'n07'],
                'id': 'n10',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 10,
                'record': 'double/S10#',
                'symbol': 'S_10'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n03', 'n07'],
                'id': 'n11',
                'kind': 'section',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 10,
                'record': 'double/S10b#',
                'symbol': 'S_10b'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n04', 'n09', 'n10', 'n11'],
                'id': 'n12',
                'kind': 'preimage',
                'magnetic_type': 'I',
                'node': 'n06',
                'normal': True,
                'normalizer': 'n15',
                'order': 20,
                'record': 'double/2S10#',
                'symbol': '2S_10'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n05', 'n09'],
                'id': 'n13',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n07',
                'normal': True,
                'normalizer': 'n15',
                'order': 20,
                'record': 'magnetic-double/2C5-1p#',
                'symbol': "2C_51'"
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n06', 'n09'],
                'id': 'n14',
                'kind': 'preimage',
                'magnetic_type': 'III',
                'node': 'n08',
                'normal': True,
                'normalizer': 'n15',
                'order': 20,
                'record': 'magnetic-double/2S10-C5#',
                'symbol': '2S_10(C_5)'
            },
            {
                'centralizer': 'n15',
                'class_size': 1,
                'covers': ['n08', 'n12', 'n13', 'n14'],
                'id': 'n15',
                'kind': 'preimage',
                'magnetic_type': 'II',
                'node': 'n09',
                'normal': True,
                'normalizer': 'n15',
                'order': 40,
                'record': 'magnetic-double/2S10-1p#',
                'symbol': "2S_101'"
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': 'A5hg',
            'symmetrized_cube': [{'corepresentation': 'A5hg', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 3}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1E1hg',
            'symmetrized_cube': [
                {'corepresentation': '1E1hg', 'multiplicity': 1},
                {'corepresentation': '1E3hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1E1g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1E3hg',
            'symmetrized_cube': [
                {'corepresentation': '1E1hg', 'multiplicity': 1},
                {'corepresentation': '1E3hg', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1E2g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': 'A5hu',
            'symmetrized_cube': [{'corepresentation': 'A5hu', 'multiplicity': 2}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 3}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1E1hu',
            'symmetrized_cube': [
                {'corepresentation': '1E1hu', 'multiplicity': 1},
                {'corepresentation': '1E3hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1E1g', 'multiplicity': 1}
            ]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'corepresentation': '1E3hu',
            'symmetrized_cube': [
                {'corepresentation': '1E1hu', 'multiplicity': 1},
                {'corepresentation': '1E3hu', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'Ag', 'multiplicity': 1},
                {'corepresentation': '1E2g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'double/2S10#/character_table/irreps',
    'vector_corepresentations': 'magnetic/S10-1p#/corepresentations',
    'vector_products': 'magnetic/S10-1p#/fusion',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 0, '1,3': 18, '2,1': 0, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A5hg',
            'series': {
                'axial_even': {'denominator': [1, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 6, 2, 0, 0, 0, 1, 3]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 18, '2,1': 0, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1hg',
            'series': {
                'axial_even': {'denominator': [1, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 4, 2, 2, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 10, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 10, '1,3': 6, '2,1': 10, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 10, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 0, '1,3': 18, '2,1': 0, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E3hg',
            'series': {
                'axial_even': {'denominator': [1, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 4, 0, 2, 2, 2, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 9, '1,2': 0, '1,3': 18, '2,1': 0, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A5hu',
            'series': {
                'axial_even': {'denominator': [1, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 6, 2, 0, 0, 0, 1, 3]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 18, '2,1': 0, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E1hu',
            'series': {
                'axial_even': {'denominator': [1, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 4, 2, 2, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 10, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 10, '1,3': 6, '2,1': 10, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 10, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 5, '1,2': 0, '1,3': 18, '2,1': 0, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E3hu',
            'series': {
                'axial_even': {'denominator': [1, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 1, 0, 4, 0, 2, 2, 2, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 12, '1,3': 0, '2,1': 0, '2,2': 8, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 12, '1,3': 6, '2,1': 12, '2,2': 8, '3,1': 6},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 12, '2,2': 8, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 7, '1,2': 0, '1,3': 18, '2,1': 0, '2,2': 8, '3,1': 18},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1/2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 5], 'numerator': [1, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [1, 3, 0, 0, 0, 4, 2, 2, 0, 2, 1, 1]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 36, '1,3': 0, '2,1': 0, '2,2': 44, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 12, '1,2': 36, '1,3': 36, '2,1': 36, '2,2': 44, '3,1': 36},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 36, '2,2': 44, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 18, '1,2': 0, '1,3': 60, '2,1': 0, '2,2': 44, '3,1': 60},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(3/2)',
            'series': {
                'axial_even': {'denominator': [1, 1, 5], 'numerator': [2, 0, 2, 0, 2]},
                'axial_odd': {'denominator': [2, 2, 10], 'numerator': [2, 6, 4, 8, 4, 8, 6, 8, 4, 8, 4, 2]},
                'polar_even': {'denominator': [2, 2, 10], 'numerator': [2, 0, 4, 0, 4, 0, 6, 0, 4, 0, 4]},
                'polar_odd': {'denominator': [2, 2, 10], 'numerator': [2, 0, 4, 0, 4, 0, 6, 0, 4, 0, 4]}
            }
        }
    ]
}
