# D6h-D3d (D_6h(D_3d)): data/json/D6h-D3d.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A1g', 'A2g', 'E1g', 'A1u', 'A2u', 'E1u'],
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/0/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/1/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/2/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/3/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/4/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/5/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/6/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/7/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/8/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/9/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/10/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1g',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'A2g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/12/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/13/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1g',
                'b': 'E1u',
                'couplings': [
                    {
                        'N': Rational(6,1),
                        'c': 'A1u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'E1u',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
                                ]
                            }
                        ],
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/15/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/16/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/17/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/18/couplings/0',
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
                        'pointer': 'rotation/D3d#/clebsch_gordan/products/19/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1u',
                'b': 'E1u',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(6,1),
                        'c': 'A2g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'E1g',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
                                ]
                            }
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
                Rational(-1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1)
            ],
            [
                Rational(2,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(2,1),
                Rational(-1,1),
                Rational(0,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1)
            ],
            [
                Rational(1,1),
                Rational(1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(-1,1),
                Rational(1,1)
            ],
            [
                Rational(2,1),
                Rational(-1,1),
                Rational(0,1),
                Rational(-2,1),
                Rational(1,1),
                Rational(0,1)
            ]
        ],
        'classes': [['E'], ['C3'], ['C2'], ['i'], ['S6'], ['sd']],
        'rows': [['A1g'], ['A2g'], ['E1g'], ['A1u'], ['A2u'], ['E1u']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1g'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A2g'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1g'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1u'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A2u'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))],
                    [Rational(1,1), Rational(0,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'E1u'
        }
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n27'
    },
    'fusion': {
        'corepresentations': ['A1g', 'A2g', 'E1g', 'A1u', 'A2u', 'E1u'],
        'products': [
            {'a': 'A1g', 'b': 'A1g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2g', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A1u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'A2u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A1g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2g', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1g', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A1u', 'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'A2u', 'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]},
            {'a': 'A2g', 'b': 'E1u', 'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]},
            {
                'a': 'E1g',
                'b': 'E1g',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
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
                    {'corepresentation': 'E1u', 'multiplicity': 1}
                ]
            },
            {'a': 'A1u', 'b': 'A1u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'A2u', 'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]},
            {'a': 'A1u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'A2u', 'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]},
            {'a': 'A2u', 'b': 'E1u', 'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]},
            {
                'a': 'E1u',
                'b': 'E1u',
                'terms': [
                    {'corepresentation': 'A1g', 'multiplicity': 1},
                    {'corepresentation': 'A2g', 'multiplicity': 1},
                    {'corepresentation': 'E1g', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/D6h#',
        'H': 'rotation/D3d#',
        'abstract_type': 'rotation/D6h#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'B1u',
                'jahn': 'aeV[V2]',
                'properties': [
                    'piezomagnetism',
                    'the real part of second-harmonic generation by a magnetic dipole',
                    'the magnetoelectric effect quadratic in the electric field'
                ],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'B1g',
                'jahn': 'ae[V2]V',
                'properties': ['linear magnetoresistance', 'the magneto-optic Kerr effect'],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'B1u',
                'jahn': 'aeV3',
                'properties': [
                    'the linear magneto-Seebeck effect',
                    'the linear magneto-Peltier effect',
                    'the real part of the second-order susceptibility of a magnetic dipole'
                ],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'B1g',
                'jahn': 'a{V2}[V2]',
                'properties': [
                    'the quadratic anomalous Hall effect',
                    'the quadratic magneto-optic Kerr effect',
                    'nonmutual optical activity'
                ],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'B1g',
                'jahn': 'aV4',
                'properties': ['the imaginary part of the third-order susceptibility'],
                'spaces': ['polar-2', 'axial-1', 'electrogyration', 'electrogyration', 'photoelastic']
            },
            {
                'irrep': 'B1g',
                'jahn': 'aV2[V2]',
                'properties': [
                    'the imaginary part of second-harmonic generation induced by an electric field'
                ],
                'spaces': ['electrogyration', 'photoelastic']
            },
            {
                'irrep': 'B1g',
                'jahn': 'aV[V3]',
                'properties': ['the imaginary part of third-harmonic generation'],
                'spaces': ['third-harmonic']
            }
        ],
        'antiunitary_character': 'B1g',
        'centralizer': {'normalizer_index': 6, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': 'rotation/D6h#/group/gap_smallgroup_id',
        'hermann_mauguin': "6'/m'mm'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D6#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D3h#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D6h#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D6h#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n27',
        'normalizer': {'index': 2, 'symbol': "D_6h1'"},
        'preimage': 'magnetic-double/2D6h-D3d#',
        'symbol': 'D_6h(D_3d)',
        'symmetry_number': 'rotation/D6h#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D6h#/subduction_basis',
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
                    {
                        'components': [
                            {
                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                'exponents': '1,1'
                            }
                        ],
                        'degree': 2
                    },
                    {
                        'components': [{'exponents': '3,0', 'q': [1, 1]}, {'exponents': '0,3', 'q': [-1, 1]}],
                        'degree': 3,
                        'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D3d#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D3d#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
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
                    {
                        'components': [
                            {
                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                'exponents': '1,1'
                            }
                        ],
                        'degree': 2
                    },
                    {
                        'components': [
                            {'e': Rational(1,1), 'exponents': '6,0'},
                            {'e': Rational(1,1), 'exponents': '0,6'}
                        ],
                        'degree': 6
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D3d#/subduction_unitary/levels/1/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D3d#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients'
                }
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/g/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/u/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/g/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/u/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/g/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/u/table/0/A1g'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/g/table/1/A1g'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/u/table/2/A1g'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/g/table/3/A1g'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/u/table/4/A1g'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/g/table/0/B1g'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/u/table/1/B1g'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/g/table/2/B1g'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/u/table/3/B1g'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/g/table/4/B1g'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/u/table/0/B1g'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/g/table/1/B1g'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/u/table/2/B1g'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/g/table/3/B1g'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D6h#/subduction_o3/parities/u/table/4/B1g'
            }
        ],
        'rings': {
            'axial_even': 'rotation/D6#/invariants',
            'axial_odd': 'rotation/D3h#/invariants',
            'polar_even': 'rotation/D6h#/invariants',
            'polar_odd': 'rotation/D6h#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 0},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 0},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 1},
                {'a': 2, 'b': 2, 'count': 6},
                {'a': 2, 'b': 3, 'count': 5},
                {'a': 2, 'b': 4, 'count': 11},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 4},
                {'a': 4, 'b': 2, 'count': 11},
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
                        {
                            '0,2,0;1,0,0': Rational(-1,1),
                            '1,1,0;0,1,0': Rational(-2,1),
                            '2,0,0;1,0,0': Rational(1,1)
                        }
                    ]
                },
                'rotation/D6h#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D6h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D6h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 2},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 5},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 11},
                    {'a': 3, 'b': 1, 'count': 2},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 8},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 11},
                    {'a': 5, 'b': 1, 'count': 5}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,1,0;0,2,1': Rational(-1,1),
                                '0,1,0;2,0,1': Rational(1,1),
                                '1,0,0;1,1,1': Rational(2,1)
                            },
                            {'0,0,1;0,3,0': Rational(-1,1), '0,0,1;2,1,0': Rational(3,1)}
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D6h#/invariants/vector_pairs/0/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'0,3,0;0,0,1': Rational(-1,1), '2,1,0;0,0,1': Rational(3,1)},
                            {
                                '0,2,1;0,1,0': Rational(-1,1),
                                '1,1,1;1,0,0': Rational(2,1),
                                '2,0,1;0,1,0': Rational(1,1)
                            }
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/D6h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D6h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D6h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D6h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D6h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D6h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 1},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 5},
                    {'a': 2, 'b': 4, 'count': 11},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 4},
                    {'a': 4, 'b': 2, 'count': 11},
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
                            {
                                '0,2,0;1,0,0': Rational(-1,1),
                                '1,1,0;0,1,0': Rational(-2,1),
                                '2,0,0;1,0,0': Rational(1,1)
                            }
                        ]
                    },
                    'rotation/D6h#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D6h#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D6h#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 2},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 5},
                    {'a': 2, 'b': 1, 'count': 1},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 5},
                    {'a': 2, 'b': 4, 'count': 11},
                    {'a': 3, 'b': 1, 'count': 2},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 8},
                    {'a': 4, 'b': 1, 'count': 4},
                    {'a': 4, 'b': 2, 'count': 11},
                    {'a': 5, 'b': 1, 'count': 5}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [{'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)}]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,1,0;0,2,1': Rational(-1,1),
                                '0,1,0;2,0,1': Rational(1,1),
                                '1,0,0;1,1,1': Rational(2,1)
                            },
                            {'0,0,1;0,3,0': Rational(-1,1), '0,0,1;2,1,0': Rational(3,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {
                                '0,2,0;1,0,0': Rational(-1,1),
                                '1,1,0;0,1,0': Rational(-2,1),
                                '2,0,0;1,0,0': Rational(1,1)
                            }
                        ]
                    },
                    'rotation/D6h#/invariants/vector_pairs/2/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'0,3,0;0,0,1': Rational(-1,1), '2,1,0;0,0,1': Rational(3,1)},
                            {
                                '0,2,1;0,1,0': Rational(-1,1),
                                '1,1,1;1,0,0': Rational(2,1),
                                '2,0,1;0,1,0': Rational(1,1)
                            }
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/D3h#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/D3h#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D6h-D3d.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1g',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2g',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1g',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B2g', 'multiplicity': 1},
                        {'irrep': 'E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 4]},
                    'electric-toroidal': {'count': [0, 0, 0, 2, 0]},
                    'magnetic': {'count': [0, 2, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 2, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 2, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 1, 0, 1, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1u',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2u',
                'operators': {'terms': [{'irrep': 'A1g', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [0, 0, 0, 0, 0]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 0, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1u',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 1},
                        {'irrep': 'B2g', 'multiplicity': 1},
                        {'irrep': 'E2g', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'electric': [2], 'magnetic': [1], 'magnetic-toroidal': [2]}
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 0, 4]},
                    'electric-toroidal': {'count': [0, 0, 0, 2, 0]},
                    'magnetic': {'count': [0, 2, 0, 3, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 1, 0, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 1, 0, 2]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 0, 2, 0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 2, 0, 1, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 0, 1, 0, 1, 0, 2]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 2},
                        {'irrep': 'B2g', 'multiplicity': 1},
                        {'irrep': 'E1g', 'multiplicity': 1},
                        {'irrep': 'E2g', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 5,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 0, 5, 0, 8]},
                    'electric-toroidal': {'count': [0, 1, 0, 4, 0]},
                    'magnetic': {'count': [0, 3, 0, 6, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 3, 0, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 0, 2]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 3]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1g', 'multiplicity': 4},
                        {'irrep': 'A2g', 'multiplicity': 1},
                        {'irrep': 'B1g', 'multiplicity': 1},
                        {'irrep': 'B2g', 'multiplicity': 3},
                        {'irrep': 'E1g', 'multiplicity': 3},
                        {'irrep': 'E2g', 'multiplicity': 5}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 13,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [4, 0, 12, 0, 21]},
                    'electric-toroidal': {'count': [0, 4, 0, 13, 0]},
                    'magnetic': {'count': [0, 8, 0, 16, 0]},
                    'magnetic-toroidal': {'count': [1, 0, 9, 0, 17]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [4, 0, 8, 0, 9, 0, 4]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [0, 4, 0, 9, 0, 8, 0, 4]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 8, 0, 8, 0, 8, 0, 1]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 8, 0, 8, 0, 8]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1g',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'B2g', 'multiplicity': 1},
                {'irrep': 'E2g', 'multiplicity': 1}
            ]
        },
        {
            'corepresentation': 'E1u',
            'terms': [
                {'irrep': 'A1g', 'multiplicity': 1},
                {'irrep': 'B2g', 'multiplicity': 1},
                {'irrep': 'E2g', 'multiplicity': 1}
            ]
        }
    ],
    'orbifold': {
        'G': 'rotation/D6h#/orbifold',
        'H': 'rotation/D3d#/orbifold',
        'images': {
            'axial_even': 'rotation/D6#/orbifold',
            'axial_odd': 'rotation/D3h#/orbifold',
            'polar_even': 'rotation/D6h#/orbifold',
            'polar_odd': 'rotation/D6h#/orbifold'
        }
    },
    'permutation_representations': 'rotation/D6h#/permutation_representations',
    'representative': 1,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C6', 'elements': [1, 2], 'sign': -1},
        {'class': 'C3', 'elements': [3, 4], 'sign': 1},
        {'class': 'C2', 'elements': [5], 'sign': -1},
        {'class': 'C2p', 'elements': [6, 7, 8], 'sign': 1},
        {'class': 'C2pp', 'elements': [9, 10, 11], 'sign': -1},
        {'class': 'i', 'elements': [12], 'sign': 1},
        {'class': 'sh', 'elements': [13], 'sign': -1},
        {'class': 'S6', 'elements': [14, 15], 'sign': 1},
        {'class': 'S3', 'elements': [16, 17], 'sign': -1},
        {'class': 'sv', 'elements': [18, 19, 20], 'sign': -1},
        {'class': 'sd', 'elements': [21, 22, 23], 'sign': 1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1g',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1g',
            'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2g',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A2g',
            'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B1g',
            'terms': [{'corepresentation': 'A1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2g',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B2g',
            'terms': [{'corepresentation': 'A2g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1g',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'i': 1
                                }
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'i': 2
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E1g',
            'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1g',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'i': 2
                                }
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'i': 1
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E2g',
            'terms': [{'corepresentation': 'E1g', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1u',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1u',
            'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2u',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A2u',
            'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1u',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B1u',
            'terms': [{'corepresentation': 'A1u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2u',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B2u',
            'terms': [{'corepresentation': 'A2u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1u',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'i': 1
                                }
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'i': 2
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E1u',
            'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1u',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'i': 2
                                }
                            ]
                        },
                        {
                            'mu': 2,
                            'terms': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'i': 1
                                }
                            ]
                        }
                    ]
                }
            ],
            'irrep': 'E2u',
            'terms': [{'corepresentation': 'E1u', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 81,
            'blocks': [
                {
                    'J': 0,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 5
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 2},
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
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 5
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'A1u', 'kappa': 1},
                    'kappa': 1,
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
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 5
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -7
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 2},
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
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 5
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -7
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 3},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 8
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -8
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'A1u', 'kappa': 1},
                    'kappa': 1,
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
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A1u',
                    'dim': 1,
                    'from': {'irrep': 'B1u', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 9, 'q': [1, 1]}, {'m': -9, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'A2u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A2u',
                    'dim': 1,
                    'from': {'irrep': 'B2u', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 9}, {'e': Rational(1,1), 'm': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 5
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E1u', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -7
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'E1u',
                    'dim': 2,
                    'from': {'irrep': 'E2u', 'kappa': 3},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 8
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -8
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'A1g', 'kappa': 2},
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
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A1g',
                    'dim': 1,
                    'from': {'irrep': 'B1g', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 9}, {'e': Rational(1,1), 'm': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'A2g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A2g',
                    'dim': 1,
                    'from': {'irrep': 'B2g', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 9, 'q': [1, 1]}, {'m': -9, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -1
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 1
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 5
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -5
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E1g', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -7
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 7
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 3},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 8
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -8
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1g',
                    'dim': 2,
                    'from': {'irrep': 'E2g', 'kappa': 4},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -10
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 10
                                }
                            ],
                            'mu': 2
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/D6h#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'A1g': 1, 'A1u': 0, 'A2g': 0, 'A2u': 0, 'E1g': 0, 'E1u': 0},
            {'A1g': 0, 'A1u': 0, 'A2g': 1, 'A2u': 0, 'E1g': 1, 'E1u': 0},
            {'A1g': 1, 'A1u': 0, 'A2g': 0, 'A2u': 0, 'E1g': 2, 'E1u': 0},
            {'A1g': 1, 'A1u': 0, 'A2g': 2, 'A2u': 0, 'E1g': 2, 'E1u': 0},
            {'A1g': 2, 'A1u': 0, 'A2g': 1, 'A2u': 0, 'E1g': 3, 'E1u': 0},
            {'A1g': 1, 'A1u': 0, 'A2g': 2, 'A2u': 0, 'E1g': 4, 'E1u': 0},
            {'A1g': 3, 'A1u': 0, 'A2g': 2, 'A2u': 0, 'E1g': 4, 'E1u': 0}
        ],
        'u': [
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 0, 'E1g': 0, 'E1u': 0},
            {'A1g': 0, 'A1u': 0, 'A2g': 0, 'A2u': 1, 'E1g': 0, 'E1u': 1},
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 0, 'E1g': 0, 'E1u': 2},
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 2, 'E1g': 0, 'E1u': 2},
            {'A1g': 0, 'A1u': 2, 'A2g': 0, 'A2u': 1, 'E1g': 0, 'E1u': 3},
            {'A1g': 0, 'A1u': 1, 'A2g': 0, 'A2u': 2, 'E1g': 0, 'E1u': 4},
            {'A1g': 0, 'A1u': 3, 'A2g': 0, 'A2u': 2, 'E1g': 0, 'E1u': 4}
        ]
    },
    'subduction_o3': 'rotation/D3d#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/D6h#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {
                'magnetic_type': 'III',
                'node': 'n01',
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n02', 'record': 'rotation/C2#', 'symbol': 'C_2'},
            {
                'magnetic_type': 'III',
                'node': 'n03',
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n04', 'record': 'rotation/S2#', 'symbol': 'S_2'},
            {
                'magnetic_type': 'III',
                'node': 'n05',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n06',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n07', 'record': 'rotation/C1v#', 'symbol': 'C_1v'},
            {'magnetic_type': 'I', 'node': 'n08', 'record': 'rotation/C3#', 'symbol': 'C_3'},
            {
                'magnetic_type': 'III',
                'node': 'n09',
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n10',
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n11',
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 1, 'node': 'n07'}
            },
            {'magnetic_type': 'I', 'node': 'n12', 'record': 'rotation/C2h#', 'symbol': 'C_2h'},
            {
                'magnetic_type': 'III',
                'node': 'n13',
                'record': 'magnetic/C2v-C2#',
                'symbol': 'C_2v(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n14',
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n15',
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n07'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n16',
                'record': 'magnetic/C6-C3#',
                'symbol': 'C_6(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {'magnetic_type': 'I', 'node': 'n17', 'record': 'rotation/D3#', 'symbol': 'D_3'},
            {
                'magnetic_type': 'III',
                'node': 'n18',
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {'magnetic_type': 'I', 'node': 'n19', 'record': 'rotation/S6#', 'symbol': 'S_6'},
            {
                'magnetic_type': 'III',
                'node': 'n20',
                'record': 'magnetic/C3h-C3#',
                'symbol': 'C_3h(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n21',
                'record': 'magnetic/C3v-C3#',
                'symbol': 'C_3v(C_3)',
                'unitary': {'member': 0, 'node': 'n08'}
            },
            {'magnetic_type': 'I', 'node': 'n22', 'record': 'rotation/C3v#', 'symbol': 'C_3v'},
            {
                'magnetic_type': 'III',
                'node': 'n23',
                'record': 'magnetic/D2h-C2h#',
                'symbol': 'D_2h(C_2h)',
                'unitary': {'member': 0, 'node': 'n12'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n24',
                'record': 'magnetic/D6-D3#',
                'symbol': 'D_6(D_3)',
                'unitary': {'member': 0, 'node': 'n17'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n25',
                'record': 'magnetic/C6h-S6#',
                'symbol': 'C_6h(S_6)',
                'unitary': {'member': 0, 'node': 'n19'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n26',
                'record': 'magnetic/C6v-C3v#',
                'symbol': 'C_6v(C_3v)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {'magnetic_type': 'I', 'node': 'n27', 'record': 'rotation/D3d#', 'symbol': 'D_3d'},
            {
                'magnetic_type': 'III',
                'node': 'n28',
                'record': 'magnetic/D3h-D3#',
                'symbol': 'D_3h(D_3)',
                'unitary': {'member': 0, 'node': 'n17'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n29',
                'record': 'magnetic/D3d-S6#',
                'symbol': 'D_3d(S_6)',
                'unitary': {'member': 0, 'node': 'n19'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n30',
                'record': 'magnetic/D3h-C3v#',
                'symbol': 'D_3h(C_3v)',
                'unitary': {'member': 0, 'node': 'n22'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n31',
                'record': 'magnetic/D6h-D3d#',
                'symbol': 'D_6h(D_3d)',
                'unitary': {'member': 0, 'node': 'n27'}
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
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'A2g', 'multiplicity': 1},
                {'corepresentation': 'E1g', 'multiplicity': 1}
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
                {'corepresentation': 'A1u', 'multiplicity': 1},
                {'corepresentation': 'A2u', 'multiplicity': 1},
                {'corepresentation': 'E1u', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1g', 'multiplicity': 1},
                {'corepresentation': 'E1g', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/D3d#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2g',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 8, '1,3': 0, '2,1': 0, '2,2': 14, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 11, '2,1': 8, '2,2': 14, '3,1': 11},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 8, '2,2': 14, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 14, '3,1': 9},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1g',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 1, 2, 2, 1, 0, 1]},
                'axial_odd': {'denominator': [1, 1, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 1, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 1, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 0, '2,1': 0, '2,2': 6, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 1, '2,2': 6, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2u',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 8, '1,3': 0, '2,1': 0, '2,2': 14, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 11, '2,1': 8, '2,2': 14, '3,1': 11},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 8, '2,2': 14, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 9, '2,1': 0, '2,2': 14, '3,1': 9},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1u',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 1, 2, 2, 1, 0, 1]},
                'axial_odd': {'denominator': [1, 1, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 1, 0, 2]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [1, 0, 1, 0, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 15, '1,3': 0, '2,1': 0, '2,2': 32, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 8, '1,2': 15, '1,3': 25, '2,1': 15, '2,2': 32, '3,1': 25},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 15, '2,2': 32, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 0, '1,3': 21, '2,1': 0, '2,2': 32, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [2, 1, 1, 2]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [2, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [2, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [2, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 41, '1,3': 0, '2,1': 0, '2,2': 82, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 20, '1,2': 41, '1,3': 66, '2,1': 41, '2,2': 82, '3,1': 66},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 41, '2,2': 82, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 18, '1,2': 0, '1,3': 60, '2,1': 0, '2,2': 82, '3,1': 60},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [4, 0, 8, 1, 8, 0, 4]},
                'axial_odd': {'denominator': [1, 2, 6], 'numerator': [4, 4, 4, 4, 5, 3, 1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [4, 0, 8, 0, 9, 0, 4]},
                'polar_odd': {'denominator': [2, 2, 6], 'numerator': [4, 0, 8, 0, 9, 0, 4]}
            }
        }
    ]
}
