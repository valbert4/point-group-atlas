# D6-D3 (D_6(D_3)): data/json/D6-D3.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A1', 'A2', 'E1'],
        'kind': 'table',
        'products': [
            {
                'a': 'A1',
                'b': 'A1',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D3#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'A2',
                'couplings': [
                    {
                        'c': 'A2',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D3#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E1',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D3#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'A2',
                'couplings': [
                    {
                        'c': 'A1',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/D3#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E1',
                'couplings': [
                    {
                        'c': 'E1',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/D3#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E1',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1',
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
                        'c': 'A2',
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
                        'N': Rational(1,1),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}]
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
            [Rational(1,1), Rational(1,1), Rational(1,1)],
            [Rational(1,1), Rational(1,1), Rational(-1,1)],
            [Rational(2,1), Rational(-1,1), Rational(0,1)]
        ],
        'classes': [['E'], ['C3'], ['C2']],
        'rows': [['A1'], ['A2'], ['E1']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A1'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A2'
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
            'irrep': 'E1'
        }
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n07'
    },
    'fusion': {
        'corepresentations': ['A1', 'A2', 'E1'],
        'products': [
            {'a': 'A1', 'b': 'A1', 'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'A2', 'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]},
            {'a': 'A1', 'b': 'E1', 'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'A2', 'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]},
            {'a': 'A2', 'b': 'E1', 'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]},
            {
                'a': 'E1',
                'b': 'E1',
                'terms': [
                    {'corepresentation': 'A1', 'multiplicity': 1},
                    {'corepresentation': 'A2', 'multiplicity': 1},
                    {'corepresentation': 'E1', 'multiplicity': 1}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/D6#',
        'H': 'rotation/D3#',
        'abstract_type': 'rotation/D6#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'B1',
                'jahn': 'aeV[V2]',
                'properties': [
                    'piezomagnetism',
                    'the real part of second-harmonic generation by a magnetic dipole',
                    'the magnetoelectric effect quadratic in the electric field'
                ],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'B1',
                'jahn': 'ae[V2]V',
                'properties': ['linear magnetoresistance', 'the magneto-optic Kerr effect'],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'B1',
                'jahn': 'aV[V2]',
                'properties': ['the piezotoroidic effect', 'the imaginary part of second-harmonic generation'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'B1',
                'jahn': 'a[V2]V',
                'properties': ['spontaneous gyrotropic birefringence'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'B1',
                'jahn': 'aeV3',
                'properties': [
                    'the linear magneto-Seebeck effect',
                    'the linear magneto-Peltier effect',
                    'the real part of the second-order susceptibility of a magnetic dipole'
                ],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'B1',
                'jahn': 'aV3',
                'properties': ['the imaginary part of the second-order susceptibility'],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'B1',
                'jahn': 'a{V2}[V2]',
                'properties': [
                    'the quadratic anomalous Hall effect',
                    'the quadratic magneto-optic Kerr effect',
                    'nonmutual optical activity'
                ],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'B1',
                'jahn': 'aV4',
                'properties': ['the imaginary part of the third-order susceptibility'],
                'spaces': ['polar-2', 'axial-1', 'electrogyration', 'electrogyration', 'photoelastic']
            },
            {
                'irrep': 'B1',
                'jahn': 'aV2[V2]',
                'properties': [
                    'the imaginary part of second-harmonic generation induced by an electric field'
                ],
                'spaces': ['electrogyration', 'photoelastic']
            },
            {
                'irrep': 'B1',
                'jahn': 'aV[V3]',
                'properties': ['the imaginary part of third-harmonic generation'],
                'spaces': ['third-harmonic']
            }
        ],
        'antiunitary_character': 'B1',
        'centralizer': {'normalizer_index': 6, 'symbol': "C_2h1'"},
        'gap_smallgroup_id': 'rotation/D6#/group/gap_smallgroup_id',
        'hermann_mauguin': "6'22'",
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
                'record': 'rotation/D6#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D3h#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n07',
        'normalizer': {'index': 4, 'symbol': "D_6h1'"},
        'preimage': 'magnetic-double/2D6-D3#',
        'symbol': 'D_6(D_3)',
        'symmetry_number': 'rotation/D6#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D6#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A1',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A2',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'E1',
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
                            {'e': Rational(1,1), 'exponents': '3,0'},
                            {'e': Rational(1,1), 'exponents': '0,3'}
                        ],
                        'degree': 3
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/D3#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/D3#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
                }
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/g/table/0/A1'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/u/table/1/A1'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/g/table/2/A1'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/u/table/3/A1'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/g/table/4/A1'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/u/table/0/A1'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/g/table/1/A1'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/u/table/2/A1'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/g/table/3/A1'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/u/table/4/A1'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/g/table/0/B1'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/u/table/1/B1'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/g/table/2/B1'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/u/table/3/B1'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/g/table/4/B1'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/u/table/0/B1'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/g/table/1/B1'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/u/table/2/B1'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/g/table/3/B1'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D6#/subduction_o3/parities/u/table/4/B1'
            }
        ],
        'rings': {
            'axial_even': 'rotation/D6#/invariants',
            'axial_odd': 'rotation/D3h#/invariants',
            'polar_even': 'rotation/D6#/invariants',
            'polar_odd': 'rotation/D3h#/invariants'
        },
        'two_vectors': {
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
            'kinds': ['polar_even', 'axial_odd'],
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
                'rotation/D6#/invariants/vector_pairs/1/polynomials/4',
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
        'vector_pairs': [
            {
                'counts': 'rotation/D6#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D6#/invariants/vector_pairs/0/polynomials'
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
                'kinds': ['polar_even', 'polar_odd'],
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
                    'rotation/D6#/invariants/vector_pairs/0/polynomials/4',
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
                'counts': 'rotation/D6#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D6#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D3h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D3h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D3h#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D3h#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D3h#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': 'rotation/D3h#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D6#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D6#/invariants/vector_pairs/2/polynomials'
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
                    'rotation/D6#/invariants/vector_pairs/2/polynomials/4',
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
        'file': 'data/level_couplings/D6-D3.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A1',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 0, 0, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 6], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 6], 'numerator': [0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A2',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 1, 0, 1]},
                    'electric-toroidal': {'count': [1, 0, 1, 0, 1]},
                    'magnetic': {'count': [0, 0, 0, 1, 1]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 1]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [1, 6], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 6], 'numerator': [0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 2,
                'kramers': False,
                'level': 'E1',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E2', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 0, 2, 2, 4]},
                    'electric-toroidal': {'count': [1, 0, 2, 2, 4]},
                    'magnetic': {'count': [0, 2, 1, 3, 2]},
                    'magnetic-toroidal': {'count': [0, 2, 1, 3, 2]}
                },
                'series': {
                    'electric': {'denominator': [2, 6], 'numerator': [1, 0, 1, 2, 2, 1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 6], 'numerator': [1, 0, 1, 2, 2, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 6], 'numerator': [0, 2, 1, 1, 1, 1, 2]},
                    'magnetic-toroidal': {'denominator': [2, 6], 'numerator': [0, 2, 1, 1, 1, 1, 2]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 2},
                        {'irrep': 'B2', 'multiplicity': 1},
                        {'irrep': 'E1', 'multiplicity': 1},
                        {'irrep': 'E2', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 5,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [2, 1, 5, 4, 8]},
                    'electric-toroidal': {'count': [2, 1, 5, 4, 8]},
                    'magnetic': {'count': [0, 3, 3, 6, 6]},
                    'magnetic-toroidal': {'count': [0, 3, 3, 6, 6]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [2, 1, 1, 2]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [2, 1, 1, 2]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [0, 3]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 3]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 4},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'irrep': 'B1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 3},
                        {'irrep': 'E1', 'multiplicity': 3},
                        {'irrep': 'E2', 'multiplicity': 5}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 13,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [4, 4, 12, 13, 21]},
                    'electric-toroidal': {'count': [4, 4, 12, 13, 21]},
                    'magnetic': {'count': [1, 8, 9, 16, 17]},
                    'magnetic-toroidal': {'count': [1, 8, 9, 16, 17]}
                },
                'series': {
                    'electric': {'denominator': [1, 6], 'numerator': [4, 0, 8, 1, 8, 0, 4]},
                    'electric-toroidal': {'denominator': [1, 6], 'numerator': [4, 0, 8, 1, 8, 0, 4]},
                    'magnetic': {'denominator': [1, 6], 'numerator': [1, 7, 1, 7, 1, 7, 1]},
                    'magnetic-toroidal': {'denominator': [1, 6], 'numerator': [1, 7, 1, 7, 1, 7, 1]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'E1',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'B2', 'multiplicity': 1},
                {'irrep': 'E2', 'multiplicity': 1}
            ]
        }
    ],
    'orbifold': {
        'G': 'rotation/D6#/orbifold',
        'H': 'rotation/D3#/orbifold',
        'images': {
            'axial_even': 'rotation/D6#/orbifold',
            'axial_odd': 'rotation/D3h#/orbifold',
            'polar_even': 'rotation/D6#/orbifold',
            'polar_odd': 'rotation/D3h#/orbifold'
        }
    },
    'permutation_representations': 'rotation/D6#/permutation_representations',
    'representative': 1,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C6', 'elements': [1, 2], 'sign': -1},
        {'class': 'C3', 'elements': [3, 4], 'sign': 1},
        {'class': 'C2', 'elements': [5], 'sign': -1},
        {'class': 'C2p', 'elements': [6, 7, 8], 'sign': 1},
        {'class': 'C2pp', 'elements': [9, 10, 11], 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1',
            'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A2',
            'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A1',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B1',
            'terms': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A2',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B2',
            'terms': [{'corepresentation': 'A2', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1',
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
            'irrep': 'E1',
            'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'E1',
                    'partners': [
                        {
                            'mu': 1,
                            'terms': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2}]
                        },
                        {
                            'mu': 2,
                            'terms': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1}]
                        }
                    ]
                }
            ],
            'irrep': 'E2',
            'terms': [{'corepresentation': 'E1', 'multiplicity': 1}]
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 2}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 2}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 2},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 2},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 2}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 2},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 2},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 3},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 2},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 2}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 3},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 8}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -8}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 2},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 2},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 2},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 2},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 3},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 2},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 3},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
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
                    'corepresentation': 'A1',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 2},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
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
                    'corepresentation': 'A2',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 2},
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
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E1', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 2}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 3},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 8}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -8}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'E1',
                    'dim': 2,
                    'from': {'irrep': 'E2', 'kappa': 4},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': -10}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'm': 10}],
                            'mu': 2
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/D6#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'A1': 1, 'A2': 0, 'E1': 0},
            {'A1': 0, 'A2': 1, 'E1': 1},
            {'A1': 1, 'A2': 0, 'E1': 2},
            {'A1': 1, 'A2': 2, 'E1': 2},
            {'A1': 2, 'A2': 1, 'E1': 3},
            {'A1': 1, 'A2': 2, 'E1': 4},
            {'A1': 3, 'A2': 2, 'E1': 4}
        ],
        'u': [
            {'A1': 1, 'A2': 0, 'E1': 0},
            {'A1': 0, 'A2': 1, 'E1': 1},
            {'A1': 1, 'A2': 0, 'E1': 2},
            {'A1': 1, 'A2': 2, 'E1': 2},
            {'A1': 2, 'A2': 1, 'E1': 3},
            {'A1': 1, 'A2': 2, 'E1': 4},
            {'A1': 3, 'A2': 2, 'E1': 4}
        ]
    },
    'subduction_o3': 'rotation/D3#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/D6#/subgroup_lattice',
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
            {'magnetic_type': 'I', 'node': 'n04', 'record': 'rotation/C3#', 'symbol': 'C_3'},
            {
                'magnetic_type': 'III',
                'node': 'n05',
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n06',
                'record': 'magnetic/C6-C3#',
                'symbol': 'C_6(C_3)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {'magnetic_type': 'I', 'node': 'n07', 'record': 'rotation/D3#', 'symbol': 'D_3'},
            {
                'magnetic_type': 'III',
                'node': 'n08',
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'member': 0, 'node': 'n04'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n09',
                'record': 'magnetic/D6-D3#',
                'symbol': 'D_6(D_3)',
                'unitary': {'member': 0, 'node': 'n07'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A1',
            'symmetrized_cube': [{'corepresentation': 'A1', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A2',
            'symmetrized_cube': [{'corepresentation': 'A2', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A1', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'A2', 'multiplicity': 1}],
            'corepresentation': 'E1',
            'symmetrized_cube': [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'A2', 'multiplicity': 1},
                {'corepresentation': 'E1', 'multiplicity': 1}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A1', 'multiplicity': 1},
                {'corepresentation': 'E1', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/D3#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A1',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 6, '3,1': 2},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A2',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 2, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 3], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 9, '2,1': 4, '2,2': 14, '3,1': 9},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 11, '2,1': 8, '2,2': 14, '3,1': 11},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 11, '2,1': 8, '2,2': 14, '3,1': 11},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 9, '2,1': 8, '2,2': 14, '3,1': 9},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'E1',
            'series': {
                'axial_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 1, 2, 2, 1, 0, 1]},
                'axial_odd': {'denominator': [1, 1, 3], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 6], 'numerator': [1, 0, 1, 2, 2, 1, 0, 1]},
                'polar_odd': {'denominator': [1, 1, 3], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 6, '1,2': 15, '1,3': 21, '2,1': 11, '2,2': 32, '3,1': 21},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 8, '1,2': 15, '1,3': 25, '2,1': 15, '2,2': 32, '3,1': 25},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 8, '1,2': 15, '1,3': 25, '2,1': 15, '2,2': 32, '3,1': 25},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 6, '1,2': 11, '1,3': 21, '2,1': 15, '2,2': 32, '3,1': 21},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [2, 1, 1, 2]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [2, 1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [2, 1, 1, 2]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [2, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 18, '1,2': 41, '1,3': 60, '2,1': 33, '2,2': 82, '3,1': 60},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 20, '1,2': 41, '1,3': 66, '2,1': 41, '2,2': 82, '3,1': 66},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 20, '1,2': 41, '1,3': 66, '2,1': 41, '2,2': 82, '3,1': 66},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 18, '1,2': 33, '1,3': 60, '2,1': 41, '2,2': 82, '3,1': 60},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 6], 'numerator': [4, 0, 8, 1, 8, 0, 4]},
                'axial_odd': {'denominator': [1, 2, 6], 'numerator': [4, 4, 4, 4, 5, 3, 1]},
                'polar_even': {'denominator': [1, 2, 6], 'numerator': [4, 0, 8, 1, 8, 0, 4]},
                'polar_odd': {'denominator': [1, 2, 6], 'numerator': [4, 4, 4, 4, 5, 3, 1]}
            }
        }
    ]
}
