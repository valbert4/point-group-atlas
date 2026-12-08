# O-T (O(T)): data/json/O-T.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['A', '1E', '2E', 'T'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E',
                'couplings': [
                    {
                        'c': '1E',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E',
                'couplings': [
                    {
                        'c': '2E',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': 'T',
                'couplings': [
                    {
                        'c': 'T',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/3/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E',
                'b': '1E',
                'couplings': [
                    {
                        'c': '2E',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/4/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E',
                'b': '2E',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/5/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E',
                'b': 'T',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'T',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}]
                            },
                            {'mu': 3, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E',
                'b': '2E',
                'couplings': [
                    {
                        'c': '1E',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/7/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E',
                'b': 'T',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'T',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1}]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2}
                                ]
                            },
                            {'mu': 3, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T',
                'b': 'T',
                'couplings': [
                    {
                        'c': 'A',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/9/couplings/0',
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': '1E',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': '2E',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'c': 'T',
                        'kappa': 1,
                        'phase': 'i',
                        'pointer': 'rotation/T#/clebsch_gordan/products/9/couplings/3',
                        'separation': 'exchange-symmetric'
                    },
                    {
                        'c': 'T',
                        'kappa': 2,
                        'phase': '1',
                        'pointer': 'rotation/T#/clebsch_gordan/products/9/couplings/4',
                        'separation': 'exchange-antisymmetric'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [
            [Rational(1,1), Rational(1,1), Rational(1,1), Rational(1,1)],
            [
                Rational(1,1),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1)
            ],
            [
                Rational(1,1),
                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                (Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                Rational(1,1)
            ],
            [Rational(3,1), Rational(0,1), Rational(0,1), Rational(-1,1)]
        ],
        'classes': [['E'], ['C3'], ['C32'], ['C2']],
        'rows': [['A'], ['1E'], ['2E'], ['T']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'A'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '1E'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': '2E'
        },
        {
            'N': {
                'N': Rational(1,1),
                'matrix': [
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ]
            },
            'case': 'a',
            'indicator': 1,
            'irrep': 'T'
        }
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n09'
    },
    'fusion': {
        'corepresentations': ['A', '1E', '2E', 'T'],
        'products': [
            {'a': 'A', 'b': 'A', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': 'A', 'b': '1E', 'terms': [{'corepresentation': '1E', 'multiplicity': 1}]},
            {'a': 'A', 'b': '2E', 'terms': [{'corepresentation': '2E', 'multiplicity': 1}]},
            {'a': 'A', 'b': 'T', 'terms': [{'corepresentation': 'T', 'multiplicity': 1}]},
            {'a': '1E', 'b': '1E', 'terms': [{'corepresentation': '2E', 'multiplicity': 1}]},
            {'a': '1E', 'b': '2E', 'terms': [{'corepresentation': 'A', 'multiplicity': 1}]},
            {'a': '1E', 'b': 'T', 'terms': [{'corepresentation': 'T', 'multiplicity': 1}]},
            {'a': '2E', 'b': '2E', 'terms': [{'corepresentation': '1E', 'multiplicity': 1}]},
            {'a': '2E', 'b': 'T', 'terms': [{'corepresentation': 'T', 'multiplicity': 1}]},
            {
                'a': 'T',
                'b': 'T',
                'terms': [
                    {'corepresentation': 'A', 'multiplicity': 1},
                    {'corepresentation': '1E', 'multiplicity': 1},
                    {'corepresentation': '2E', 'multiplicity': 1},
                    {'corepresentation': 'T', 'multiplicity': 2}
                ]
            }
        ]
    },
    'group': {
        'G': 'rotation/O#',
        'H': 'rotation/T#',
        'abstract_type': 'rotation/O#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'A2',
                'jahn': 'aeV[V2]',
                'properties': [
                    'piezomagnetism',
                    'the real part of second-harmonic generation by a magnetic dipole',
                    'the magnetoelectric effect quadratic in the electric field'
                ],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'A2',
                'jahn': 'ae[V2]V',
                'properties': ['linear magnetoresistance', 'the magneto-optic Kerr effect'],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'A2',
                'jahn': 'aV[V2]',
                'properties': ['the piezotoroidic effect', 'the imaginary part of second-harmonic generation'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'A2',
                'jahn': 'a[V2]V',
                'properties': ['spontaneous gyrotropic birefringence'],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'A2',
                'jahn': 'aeV3',
                'properties': [
                    'the linear magneto-Seebeck effect',
                    'the linear magneto-Peltier effect',
                    'the real part of the second-order susceptibility of a magnetic dipole'
                ],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'A2',
                'jahn': 'aV3',
                'properties': ['the imaginary part of the second-order susceptibility'],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'A2',
                'jahn': 'a{V2}[V2]',
                'properties': [
                    'the quadratic anomalous Hall effect',
                    'the quadratic magneto-optic Kerr effect',
                    'nonmutual optical activity'
                ],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'A2',
                'jahn': 'aV4',
                'properties': ['the imaginary part of the third-order susceptibility'],
                'spaces': ['polar-2', 'axial-1', 'electrogyration', 'electrogyration', 'photoelastic']
            },
            {
                'irrep': 'A2',
                'jahn': 'aV2[V2]',
                'properties': [
                    'the imaginary part of second-harmonic generation induced by an electric field'
                ],
                'spaces': ['electrogyration', 'photoelastic']
            },
            {
                'irrep': 'A2',
                'jahn': 'aV[V3]',
                'properties': ['the imaginary part of third-harmonic generation'],
                'spaces': ['third-harmonic']
            }
        ],
        'antiunitary_character': 'A2',
        'centralizer': {'normalizer_index': 24, 'symbol': "C_i1'"},
        'gap_smallgroup_id': 'rotation/O#/group/gap_smallgroup_id',
        'hermann_mauguin': "4'32'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/O#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Td#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/O#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/Td#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n09',
        'normalizer': {'index': 4, 'symbol': "O_h1'"},
        'preimage': 'magnetic-double/2O-T#',
        'symbol': 'O(T)',
        'symmetry_number': 'rotation/O#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/O#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'A',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '1E',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '3'}], 'degree': 3}],
                'hilbert_series': {'denominator': [3], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': '2E',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '3'}], 'degree': 3}],
                'hilbert_series': {'denominator': [3], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'conjugator': 'rotation/T#/subduction_unitary/levels/0/chain/image/conjugator',
                'corepresentation': 'T',
                'dim': 3,
                'generators': [
                    {'components': [{'e': Rational(1,1), 'generator': 1}], 'degree': 2},
                    {
                        'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 2}],
                        'degree': 3
                    },
                    {'components': [{'e': Rational(1,1), 'generator': 3}], 'degree': 4},
                    {
                        'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'generator': 4}],
                        'degree': 6
                    }
                ],
                'hilbert_series': {
                    'denominator': 'rotation/T#/subduction_unitary/levels/0/symmetric/generating_function/denominator',
                    'numerator': 'rotation/T#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients'
                },
                'ring': 'rotation/T#/invariants'
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/O#/subduction_o3/parities/g/table/0/A1'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/O#/subduction_o3/parities/u/table/1/A1'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/O#/subduction_o3/parities/g/table/2/A1'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/O#/subduction_o3/parities/u/table/3/A1'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/O#/subduction_o3/parities/g/table/4/A1'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/O#/subduction_o3/parities/u/table/0/A1'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/O#/subduction_o3/parities/g/table/1/A1'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/O#/subduction_o3/parities/u/table/2/A1'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/O#/subduction_o3/parities/g/table/3/A1'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/O#/subduction_o3/parities/u/table/4/A1'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/O#/subduction_o3/parities/g/table/0/A2'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/O#/subduction_o3/parities/u/table/1/A2'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/O#/subduction_o3/parities/g/table/2/A2'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/O#/subduction_o3/parities/u/table/3/A2'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/O#/subduction_o3/parities/g/table/4/A2'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/O#/subduction_o3/parities/u/table/0/A2'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/O#/subduction_o3/parities/g/table/1/A2'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/O#/subduction_o3/parities/u/table/2/A2'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/O#/subduction_o3/parities/g/table/3/A2'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/O#/subduction_o3/parities/u/table/4/A2'
            }
        ],
        'rings': {
            'axial_even': 'rotation/O#/invariants',
            'axial_odd': 'rotation/Td#/invariants',
            'polar_even': 'rotation/O#/invariants',
            'polar_odd': 'rotation/Td#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 0},
                {'a': 1, 'b': 3, 'count': 1},
                {'a': 1, 'b': 4, 'count': 1},
                {'a': 1, 'b': 5, 'count': 2},
                {'a': 2, 'b': 1, 'count': 1},
                {'a': 2, 'b': 2, 'count': 3},
                {'a': 2, 'b': 3, 'count': 3},
                {'a': 2, 'b': 4, 'count': 6},
                {'a': 3, 'b': 1, 'count': 1},
                {'a': 3, 'b': 2, 'count': 1},
                {'a': 3, 'b': 3, 'count': 4},
                {'a': 4, 'b': 1, 'count': 2},
                {'a': 4, 'b': 2, 'count': 6},
                {'a': 5, 'b': 1, 'count': 2}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {'a': 1, 'b': 1, 'basis': []},
                {'a': 1, 'b': 2, 'basis': []},
                {
                    'a': 1,
                    'b': 3,
                    'basis': [
                        {
                            '0,0,1;0,2,1': Rational(-1,1),
                            '0,0,1;2,0,1': Rational(1,1),
                            '0,1,0;0,1,2': Rational(1,1),
                            '0,1,0;2,1,0': Rational(-1,1),
                            '1,0,0;1,0,2': Rational(-1,1),
                            '1,0,0;1,2,0': Rational(1,1)
                        }
                    ]
                },
                {
                    'a': 2,
                    'b': 1,
                    'basis': [
                        {
                            '0,1,1;1,0,0': Rational(1,1),
                            '1,0,1;0,1,0': Rational(1,1),
                            '1,1,0;0,0,1': Rational(1,1)
                        }
                    ]
                },
                'rotation/O#/invariants/vector_pairs/1/polynomials/4',
                {
                    'a': 3,
                    'b': 1,
                    'basis': [
                        {
                            '0,1,2;0,1,0': Rational(-1,1),
                            '0,2,1;0,0,1': Rational(1,1),
                            '1,0,2;1,0,0': Rational(1,1),
                            '1,2,0;1,0,0': Rational(-1,1),
                            '2,0,1;0,0,1': Rational(-1,1),
                            '2,1,0;0,1,0': Rational(1,1)
                        }
                    ]
                }
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/O#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/O#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 1},
                    {'a': 1, 'b': 4, 'count': 1},
                    {'a': 1, 'b': 5, 'count': 2},
                    {'a': 2, 'b': 1, 'count': 1},
                    {'a': 2, 'b': 2, 'count': 3},
                    {'a': 2, 'b': 3, 'count': 3},
                    {'a': 2, 'b': 4, 'count': 6},
                    {'a': 3, 'b': 1, 'count': 1},
                    {'a': 3, 'b': 2, 'count': 1},
                    {'a': 3, 'b': 3, 'count': 4},
                    {'a': 4, 'b': 1, 'count': 2},
                    {'a': 4, 'b': 2, 'count': 6},
                    {'a': 5, 'b': 1, 'count': 2}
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
                                '0,0,1;0,2,1': Rational(-1,1),
                                '0,0,1;2,0,1': Rational(1,1),
                                '0,1,0;0,1,2': Rational(1,1),
                                '0,1,0;2,1,0': Rational(-1,1),
                                '1,0,0;1,0,2': Rational(-1,1),
                                '1,0,0;1,2,0': Rational(1,1)
                            }
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {
                                '0,1,1;1,0,0': Rational(1,1),
                                '1,0,1;0,1,0': Rational(1,1),
                                '1,1,0;0,0,1': Rational(1,1)
                            }
                        ]
                    },
                    'rotation/O#/invariants/vector_pairs/0/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,1,2;0,1,0': Rational(-1,1),
                                '0,2,1;0,0,1': Rational(1,1),
                                '1,0,2;1,0,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(-1,1),
                                '2,0,1;0,0,1': Rational(-1,1),
                                '2,1,0;0,1,0': Rational(1,1)
                            }
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/O#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/O#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Td#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/Td#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/Td#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/Td#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/Td#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': 'rotation/Td#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/O#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/O#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 1},
                    {'a': 1, 'b': 4, 'count': 1},
                    {'a': 1, 'b': 5, 'count': 2},
                    {'a': 2, 'b': 1, 'count': 1},
                    {'a': 2, 'b': 2, 'count': 3},
                    {'a': 2, 'b': 3, 'count': 3},
                    {'a': 2, 'b': 4, 'count': 6},
                    {'a': 3, 'b': 1, 'count': 1},
                    {'a': 3, 'b': 2, 'count': 1},
                    {'a': 3, 'b': 3, 'count': 4},
                    {'a': 4, 'b': 1, 'count': 2},
                    {'a': 4, 'b': 2, 'count': 6},
                    {'a': 5, 'b': 1, 'count': 2}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,0,1;0,2,1': Rational(-1,1),
                                '0,0,1;2,0,1': Rational(1,1),
                                '0,1,0;0,1,2': Rational(1,1),
                                '0,1,0;2,1,0': Rational(-1,1),
                                '1,0,0;1,0,2': Rational(-1,1),
                                '1,0,0;1,2,0': Rational(1,1)
                            }
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {
                                '0,1,1;1,0,0': Rational(1,1),
                                '1,0,1;0,1,0': Rational(1,1),
                                '1,1,0;0,0,1': Rational(1,1)
                            }
                        ]
                    },
                    'rotation/O#/invariants/vector_pairs/2/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,1,2;0,1,0': Rational(-1,1),
                                '0,2,1;0,0,1': Rational(1,1),
                                '1,0,2;1,0,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(-1,1),
                                '2,0,1;0,0,1': Rational(-1,1),
                                '2,1,0;0,1,0': Rational(1,1)
                            }
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/Td#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': 'rotation/Td#/invariants/vector_pairs/0/polynomials'
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/O-T.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'A',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [1, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [3, 4], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [3, 4], 'numerator': [0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '1E',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [1, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [3, 4], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [3, 4], 'numerator': [0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': '2E',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 0,
                    'operator_span': 0,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 0, 0, 1]},
                    'electric-toroidal': {'count': [1, 0, 0, 0, 1]},
                    'magnetic': {'count': [0, 0, 0, 1, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 0, 1, 0]}
                },
                'series': {
                    'electric': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'electric-toroidal': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'magnetic': {'denominator': [3, 4], 'numerator': [0, 0, 0, 1]},
                    'magnetic-toroidal': {'denominator': [3, 4], 'numerator': [0, 0, 0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 3,
                'kramers': False,
                'level': 'T',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'E', 'multiplicity': 1},
                        {'irrep': 'T2', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 2, 4]},
                    'electric-toroidal': {'count': [1, 0, 3, 2, 4]},
                    'magnetic': {'count': [0, 2, 1, 3, 3]},
                    'magnetic-toroidal': {'count': [0, 2, 1, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1, 0, 2, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [1, 0, 2, 2, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 2, 1, 1, 2]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 2, 1, 1, 2]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'E', 'multiplicity': 1},
                        {'irrep': 'T2', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 2, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 6,
                    'splits_first_order': {
                        'electric': [2],
                        'electric-toroidal': [2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 2, 4]},
                    'electric-toroidal': {'count': [1, 0, 3, 2, 4]},
                    'magnetic': {'count': [0, 2, 1, 3, 3]},
                    'magnetic-toroidal': {'count': [0, 2, 1, 3, 3]}
                },
                'series': {
                    'electric': {'denominator': [2, 4], 'numerator': [1, 0, 2, 2, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 4], 'numerator': [1, 0, 2, 2, 0, 1]},
                    'magnetic': {'denominator': [2, 4], 'numerator': [0, 2, 1, 1, 2]},
                    'magnetic-toroidal': {'denominator': [2, 4], 'numerator': [0, 2, 1, 1, 2]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 3},
                        {'irrep': 'E', 'multiplicity': 2},
                        {'irrep': 'T1', 'multiplicity': 2},
                        {'irrep': 'T2', 'multiplicity': 4}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 1},
                    'g_matrix_rank': 3,
                    'operator_span': 12,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [1, 2],
                        'magnetic-toroidal': [1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [3, 2, 6, 6, 11]},
                    'electric-toroidal': {'count': [3, 2, 6, 6, 11]},
                    'magnetic': {'count': [0, 4, 4, 9, 8]},
                    'magnetic-toroidal': {'count': [0, 4, 4, 9, 8]}
                },
                'series': {
                    'electric': {'denominator': [3, 4], 'numerator': [3, 2, 6, 3, 6, 2, 3]},
                    'electric-toroidal': {'denominator': [3, 4], 'numerator': [3, 2, 6, 3, 6, 2, 3]},
                    'magnetic': {'denominator': [3, 4], 'numerator': [0, 4, 4, 9, 4, 4]},
                    'magnetic-toroidal': {'denominator': [3, 4], 'numerator': [0, 4, 4, 9, 4, 4]}
                }
            }
        ]
    },
    'level_operators': [
        {
            'corepresentation': 'T',
            'terms': [
                {'irrep': 'A1', 'multiplicity': 1},
                {'irrep': 'E', 'multiplicity': 1},
                {'irrep': 'T2', 'multiplicity': 2}
            ]
        }
    ],
    'orbifold': {
        'G': 'rotation/O#/orbifold',
        'H': 'rotation/T#/orbifold',
        'images': {
            'axial_even': 'rotation/O#/orbifold',
            'axial_odd': 'rotation/Td#/orbifold',
            'polar_even': 'rotation/O#/orbifold',
            'polar_odd': 'rotation/Td#/orbifold'
        }
    },
    'permutation_representations': 'rotation/O#/permutation_representations',
    'representative': 1,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C4', 'elements': [1, 2, 3, 4, 5, 6], 'sign': -1},
        {'class': 'C3', 'elements': [7, 8, 9, 10, 11, 12, 13, 14], 'sign': 1},
        {'class': 'C23', 'elements': [15, 16, 17], 'sign': 1},
        {'class': 'C26', 'elements': [18, 19, 20, 21, 22, 23], 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'A',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'A2',
            'terms': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '1E',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}]
                },
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': '2E',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'E',
            'terms': [
                {'corepresentation': '1E', 'multiplicity': 1},
                {'corepresentation': '2E', 'multiplicity': 1}
            ]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'T',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                        {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 3}]}
                    ]
                }
            ],
            'irrep': 'T1',
            'terms': [{'corepresentation': 'T', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'T',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]},
                        {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}]},
                        {'mu': 3, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 3}]}
                    ]
                }
            ],
            'irrep': 'T2',
            'terms': [{'corepresentation': 'T', 'multiplicity': 1}]
        }
    ],
    'subduction_basis': {
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 61,
            'blocks': [
                {
                    'J': 0,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': -1}, {'e': Rational(-1,1), 'm': 1}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 3}
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '1E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {
                                    'e': (Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': '2E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': -1}, {'e': Rational(1,1), 'm': 1}],
                            'mu': 1
                        },
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [-1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [{'e': Rational(1,1), 'm': -2}, {'e': Rational(-1,1), 'm': 2}],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': -2}, {'e': Rational(-1,1), 'm': 2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -3},
                                {'e': Rational(-3,1), 'm': -1},
                                {'e': Rational(3,1), 'm': 1},
                                {'e': Rational(-1,1), 'm': 3}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -3, 'q': [1, 1]},
                                {'m': -1, 'q': [3, 1]},
                                {'m': 1, 'q': [3, 1]},
                                {'m': 3, 'q': [1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 3}
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'m': -3, 'q': [1, 1]},
                                {'m': -1, 'q': [5, 1]},
                                {'m': 1, 'q': [-5, 1]},
                                {'m': 3, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -3},
                                {'e': Rational(5,1), 'm': -1},
                                {'e': Rational(5,1), 'm': 1},
                                {'e': Rational(-1,1), 'm': 3}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [{'m': -2, 'q': [1, 1]}, {'m': 2, 'q': [1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': Rational(14,1), 'm': 0},
                                {'e': Rational(1,1), 'm': 4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '1E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-10,1), 'm': 0},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(1,1), 'm': 4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': '2E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': (Rational(-4,1) + Rational(-8,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-10,1), 'm': 0},
                                {'e': (Rational(-4,1) + Rational(-8,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(1,1), 'm': 4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -3, 'q': [1, 1]},
                                {'m': -1, 'q': [7, 1]},
                                {'m': 1, 'q': [7, 1]},
                                {'m': 3, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -3},
                                {'e': Rational(-7,1), 'm': -1},
                                {'e': Rational(7,1), 'm': 1},
                                {'e': Rational(-1,1), 'm': 3}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [{'m': -4, 'q': [1, 1]}, {'m': 4, 'q': [-1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -3},
                                {'e': Rational(-1,1), 'm': -1},
                                {'e': Rational(-1,1), 'm': 1},
                                {'e': Rational(1,1), 'm': 3}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -3, 'q': [1, 1]},
                                {'m': -1, 'q': [1, 1]},
                                {'m': 1, 'q': [-1, 1]},
                                {'m': 3, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [{'e': Rational(1,1), 'm': -2}, {'e': Rational(-1,1), 'm': 2}],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '1E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4},
                                {
                                    'e': (Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                },
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': '2E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                },
                                {
                                    'e': (Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -5},
                                {'e': Rational(15,1), 'm': -1},
                                {'e': Rational(-15,1), 'm': 1},
                                {'e': Rational(-1,1), 'm': 5}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -5, 'q': [1, 1]},
                                {'m': -1, 'q': [15, 1]},
                                {'m': 1, 'q': [15, 1]},
                                {'m': 5, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(5,1), 'm': -4},
                                {'e': Rational(54,1), 'm': 0},
                                {'e': Rational(5,1), 'm': 4}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -5},
                                {'e': Rational(-29,1), 'm': -3},
                                {'e': Rational(-14,1), 'm': -1},
                                {'e': Rational(14,1), 'm': 1},
                                {'e': Rational(29,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 5}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -5, 'q': [1, 1]},
                                {'m': -3, 'q': [29, 1]},
                                {'m': -1, 'q': [-14, 1]},
                                {'m': 1, 'q': [-14, 1]},
                                {'m': 3, 'q': [29, 1]},
                                {'m': 5, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-3,1), 'm': -4},
                                {'e': Rational(14,1), 'm': 0},
                                {'e': Rational(-3,1), 'm': 4}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {'m': -5, 'q': [1, 1]},
                                {'m': -3, 'q': [3, 1]},
                                {'m': -1, 'q': [-14, 1]},
                                {'m': 1, 'q': [14, 1]},
                                {'m': 3, 'q': [-3, 1]},
                                {'m': 5, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -5},
                                {'e': Rational(-3,1), 'm': -3},
                                {'e': Rational(-14,1), 'm': -1},
                                {'e': Rational(-14,1), 'm': 1},
                                {'e': Rational(-3,1), 'm': 3},
                                {'e': Rational(1,1), 'm': 5}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [{'m': -2, 'q': [1, 1]}, {'m': 2, 'q': [1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': Rational(-2,1), 'm': 0},
                                {'e': Rational(1,1), 'm': 4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'m': -6, 'q': [1, 1]},
                                {'m': -2, 'q': [-33, 1]},
                                {'m': 2, 'q': [-33, 1]},
                                {'m': 6, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '1E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6},
                                {
                                    'e': (Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                },
                                {'e': (Rational(15,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {
                                    'e': (Rational(56,1)*exp(2*pi*I*Rational(1,12)) + Rational(-28,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {'e': (Rational(15,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {
                                    'e': (Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': '2E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                },
                                {'e': (Rational(15,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {
                                    'e': (Rational(-56,1)*exp(2*pi*I*Rational(1,12)) + Rational(28,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {'e': (Rational(15,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                },
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -5, 'q': [1, 1]},
                                {'m': -3, 'q': [5, 1]},
                                {'m': -1, 'q': [-6, 1]},
                                {'m': 1, 'q': [-6, 1]},
                                {'m': 3, 'q': [5, 1]},
                                {'m': 5, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -5},
                                {'e': Rational(5,1), 'm': -3},
                                {'e': Rational(6,1), 'm': -1},
                                {'e': Rational(-6,1), 'm': 1},
                                {'e': Rational(-5,1), 'm': 3},
                                {'e': Rational(1,1), 'm': 5}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [{'m': -4, 'q': [1, 1]}, {'m': 4, 'q': [-1, 1]}],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -5},
                                {'e': Rational(11,1), 'm': -1},
                                {'e': Rational(11,1), 'm': 1},
                                {'e': Rational(1,1), 'm': 5}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -5, 'q': [1, 1]},
                                {'m': -1, 'q': [11, 1]},
                                {'m': 1, 'q': [-11, 1]},
                                {'m': 5, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(3,1), 'm': -6},
                                {'e': Rational(55,1), 'm': -2},
                                {'e': Rational(-55,1), 'm': 2},
                                {'e': Rational(-3,1), 'm': 6}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(3,1), 'm': -5},
                                {'e': Rational(-17,1), 'm': -3},
                                {'e': Rational(-18,1), 'm': -1},
                                {'e': Rational(-18,1), 'm': 1},
                                {'e': Rational(-17,1), 'm': 3},
                                {'e': Rational(3,1), 'm': 5}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -5, 'q': [3, 1]},
                                {'m': -3, 'q': [17, 1]},
                                {'m': -1, 'q': [-18, 1]},
                                {'m': 1, 'q': [18, 1]},
                                {'m': 3, 'q': [-17, 1]},
                                {'m': 5, 'q': [-3, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -6},
                                {'e': Rational(27,1), 'm': -2},
                                {'e': Rational(-27,1), 'm': 2},
                                {'e': Rational(1,1), 'm': 6}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': Rational(13,1), 'm': -2},
                                {'e': Rational(-13,1), 'm': 2},
                                {'e': Rational(-1,1), 'm': 6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '1E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': -4},
                                {'e': Rational(-11,1), 'm': -2},
                                {'e': Rational(11,1), 'm': 2},
                                {'e': (Rational(-4,1) + Rational(-8,1)*exp(2*pi*I*Rational(1,3))), 'm': 4},
                                {'e': Rational(-1,1), 'm': 6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': '2E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': (Rational(-4,1) + Rational(-8,1)*exp(2*pi*I*Rational(1,3))), 'm': -4},
                                {'e': Rational(-11,1), 'm': -2},
                                {'e': Rational(11,1), 'm': 2},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': 4},
                                {'e': Rational(-1,1), 'm': 6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -7},
                                {'e': Rational(14,1), 'm': -3},
                                {'e': Rational(-49,1), 'm': -1},
                                {'e': Rational(49,1), 'm': 1},
                                {'e': Rational(-14,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 7}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -7, 'q': [1, 1]},
                                {'m': -3, 'q': [14, 1]},
                                {'m': -1, 'q': [49, 1]},
                                {'m': 1, 'q': [49, 1]},
                                {'m': 3, 'q': [14, 1]},
                                {'m': 7, 'q': [1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(7,1), 'm': -4},
                                {'e': Rational(50,1), 'm': 0},
                                {'e': Rational(7,1), 'm': 4}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -7},
                                {'e': Rational(-107,1), 'm': -5},
                                {'e': Rational(121,1), 'm': -3},
                                {'e': Rational(165,1), 'm': -1},
                                {'e': Rational(-165,1), 'm': 1},
                                {'e': Rational(-121,1), 'm': 3},
                                {'e': Rational(107,1), 'm': 5},
                                {'e': Rational(-1,1), 'm': 7}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -7, 'q': [1, 1]},
                                {'m': -5, 'q': [107, 1]},
                                {'m': -3, 'q': [121, 1]},
                                {'m': -1, 'q': [-165, 1]},
                                {'m': 1, 'q': [-165, 1]},
                                {'m': 3, 'q': [121, 1]},
                                {'m': 5, 'q': [107, 1]},
                                {'m': 7, 'q': [1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-25,1), 'm': -4},
                                {'e': Rational(66,1), 'm': 0},
                                {'e': Rational(-25,1), 'm': 4}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {'m': -7, 'q': [1, 1]},
                                {'m': -3, 'q': [-26, 1]},
                                {'m': -1, 'q': [39, 1]},
                                {'m': 1, 'q': [-39, 1]},
                                {'m': 3, 'q': [26, 1]},
                                {'m': 7, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -7},
                                {'e': Rational(26,1), 'm': -3},
                                {'e': Rational(39,1), 'm': -1},
                                {'e': Rational(39,1), 'm': 1},
                                {'e': Rational(26,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [1, 1]},
                                {'m': -2, 'q': [-65, 1]},
                                {'m': 2, 'q': [-65, 1]},
                                {'m': 6, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [
                                {'m': -7, 'q': [1, 1]},
                                {'m': -5, 'q': [21, 1]},
                                {'m': -3, 'q': [121, 1]},
                                {'m': -1, 'q': [165, 1]},
                                {'m': 1, 'q': [-165, 1]},
                                {'m': 3, 'q': [-121, 1]},
                                {'m': 5, 'q': [-21, 1]},
                                {'m': 7, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -7},
                                {'e': Rational(21,1), 'm': -5},
                                {'e': Rational(-121,1), 'm': -3},
                                {'e': Rational(165,1), 'm': -1},
                                {'e': Rational(165,1), 'm': 1},
                                {'e': Rational(-121,1), 'm': 3},
                                {'e': Rational(21,1), 'm': 5},
                                {'e': Rational(-1,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [5, 1]},
                                {'m': -2, 'q': [11, 1]},
                                {'m': 2, 'q': [11, 1]},
                                {'m': 6, 'q': [5, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': Rational(28,1), 'm': -4},
                                {'e': Rational(198,1), 'm': 0},
                                {'e': Rational(28,1), 'm': 4},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': Rational(-20,1), 'm': -4},
                                {'e': (Rational(64,1) + Rational(128,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-90,1), 'm': 0},
                                {'e': (Rational(64,1) + Rational(128,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-20,1), 'm': 4},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '1E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': (Rational(64,1) + Rational(128,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(364,1), 'm': -4},
                                {'e': Rational(-858,1), 'm': 0},
                                {'e': Rational(364,1), 'm': 4},
                                {'e': (Rational(64,1) + Rational(128,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '2E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': Rational(-20,1), 'm': -4},
                                {'e': (Rational(-64,1) + Rational(-128,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-90,1), 'm': 0},
                                {'e': (Rational(-64,1) + Rational(-128,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-20,1), 'm': 4},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': '2E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': (Rational(-64,1) + Rational(-128,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(364,1), 'm': -4},
                                {'e': Rational(-858,1), 'm': 0},
                                {'e': Rational(364,1), 'm': 4},
                                {'e': (Rational(-64,1) + Rational(-128,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -7, 'q': [1, 1]},
                                {'m': -3, 'q': [-42, 1]},
                                {'m': -1, 'q': [-55, 1]},
                                {'m': 1, 'q': [-55, 1]},
                                {'m': 3, 'q': [-42, 1]},
                                {'m': 7, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -7},
                                {'e': Rational(-42,1), 'm': -3},
                                {'e': Rational(55,1), 'm': -1},
                                {'e': Rational(-55,1), 'm': 1},
                                {'e': Rational(42,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [3, 1]},
                                {'m': -4, 'q': [-70, 1]},
                                {'m': 4, 'q': [70, 1]},
                                {'m': 8, 'q': [-3, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'m': -7, 'q': [5, 1]},
                                {'m': -5, 'q': [19, 1]},
                                {'m': -3, 'q': [-39, 1]},
                                {'m': -1, 'q': [143, 1]},
                                {'m': 1, 'q': [143, 1]},
                                {'m': 3, 'q': [-39, 1]},
                                {'m': 5, 'q': [19, 1]},
                                {'m': 7, 'q': [5, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(5,1), 'm': -7},
                                {'e': Rational(-19,1), 'm': -5},
                                {'e': Rational(-39,1), 'm': -3},
                                {'e': Rational(-143,1), 'm': -1},
                                {'e': Rational(143,1), 'm': 1},
                                {'e': Rational(39,1), 'm': 3},
                                {'e': Rational(19,1), 'm': 5},
                                {'e': Rational(-5,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [1, 1]},
                                {'m': -4, 'q': [78, 1]},
                                {'m': 4, 'q': [-78, 1]},
                                {'m': 8, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -7},
                                {'e': Rational(14,1), 'm': -3},
                                {'e': Rational(-15,1), 'm': -1},
                                {'e': Rational(-15,1), 'm': 1},
                                {'e': Rational(14,1), 'm': 3},
                                {'e': Rational(1,1), 'm': 7}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -7, 'q': [1, 1]},
                                {'m': -3, 'q': [14, 1]},
                                {'m': -1, 'q': [15, 1]},
                                {'m': 1, 'q': [-15, 1]},
                                {'m': 3, 'q': [-14, 1]},
                                {'m': 7, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(5,1), 'm': -6},
                                {'e': Rational(49,1), 'm': -2},
                                {'e': Rational(-49,1), 'm': 2},
                                {'e': Rational(-5,1), 'm': 6}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(5,1), 'm': -7},
                                {'e': Rational(-109,1), 'm': -5},
                                {'e': Rational(-39,1), 'm': -3},
                                {'e': Rational(143,1), 'm': -1},
                                {'e': Rational(143,1), 'm': 1},
                                {'e': Rational(-39,1), 'm': 3},
                                {'e': Rational(-109,1), 'm': 5},
                                {'e': Rational(5,1), 'm': 7}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -7, 'q': [5, 1]},
                                {'m': -5, 'q': [109, 1]},
                                {'m': -3, 'q': [-39, 1]},
                                {'m': -1, 'q': [-143, 1]},
                                {'m': 1, 'q': [143, 1]},
                                {'m': 3, 'q': [39, 1]},
                                {'m': 5, 'q': [-109, 1]},
                                {'m': 7, 'q': [-5, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-21,1), 'm': -6},
                                {'e': Rational(143,1), 'm': -2},
                                {'e': Rational(-143,1), 'm': 2},
                                {'e': Rational(21,1), 'm': 6}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -8, 'q': [1, 1]},
                                {'m': -4, 'q': [-34, 1]},
                                {'m': 4, 'q': [34, 1]},
                                {'m': 8, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': Rational(-3,1), 'm': -2},
                                {'e': Rational(3,1), 'm': 2},
                                {'e': Rational(-1,1), 'm': 6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '1E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -8},
                                {
                                    'e': (Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -6
                                },
                                {'e': (Rational(14,1)*exp(2*pi*I*Rational(1,4))), 'm': -4},
                                {
                                    'e': (Rational(52,1)*exp(2*pi*I*Rational(1,12)) + Rational(-26,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                },
                                {
                                    'e': (Rational(-52,1)*exp(2*pi*I*Rational(1,12)) + Rational(26,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                },
                                {'e': (Rational(-14,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 6
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': '2E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -8},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -6
                                },
                                {'e': (Rational(14,1)*exp(2*pi*I*Rational(1,4))), 'm': -4},
                                {
                                    'e': (Rational(-52,1)*exp(2*pi*I*Rational(1,12)) + Rational(26,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -2
                                },
                                {
                                    'e': (Rational(52,1)*exp(2*pi*I*Rational(1,12)) + Rational(-26,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 2
                                },
                                {'e': (Rational(-14,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {
                                    'e': (Rational(4,1)*exp(2*pi*I*Rational(1,12)) + Rational(-2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 6
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(-102,1), 'm': -3},
                                {'e': Rational(153,1), 'm': -1},
                                {'e': Rational(-153,1), 'm': 1},
                                {'e': Rational(102,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -9, 'q': [1, 1]},
                                {'m': -3, 'q': [102, 1]},
                                {'m': -1, 'q': [153, 1]},
                                {'m': 1, 'q': [153, 1]},
                                {'m': 3, 'q': [102, 1]},
                                {'m': 9, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-9,1), 'm': -8},
                                {'e': Rational(612,1), 'm': -4},
                                {'e': Rational(2890,1), 'm': 0},
                                {'e': Rational(612,1), 'm': 4},
                                {'e': Rational(-9,1), 'm': 8}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(33,1), 'm': -9},
                                {'e': Rational(4195,1), 'm': -7},
                                {'e': Rational(38584,1), 'm': -3},
                                {'e': Rational(51194,1), 'm': -1},
                                {'e': Rational(-51194,1), 'm': 1},
                                {'e': Rational(-38584,1), 'm': 3},
                                {'e': Rational(-4195,1), 'm': 7},
                                {'e': Rational(-33,1), 'm': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -9, 'q': [33, 1]},
                                {'m': -7, 'q': [-4195, 1]},
                                {'m': -3, 'q': [-38584, 1]},
                                {'m': -1, 'q': [51194, 1]},
                                {'m': 1, 'q': [51194, 1]},
                                {'m': 3, 'q': [-38584, 1]},
                                {'m': 7, 'q': [-4195, 1]},
                                {'m': 9, 'q': [33, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(48,1), 'm': -8},
                                {'e': Rational(931,1), 'm': -4},
                                {'e': Rational(-1430,1), 'm': 0},
                                {'e': Rational(931,1), 'm': 4},
                                {'e': Rational(48,1), 'm': 8}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(-41,1), 'm': -7},
                                {'e': Rational(292,1), 'm': -5},
                                {'e': Rational(364,1), 'm': -3},
                                {'e': Rational(286,1), 'm': -1},
                                {'e': Rational(-286,1), 'm': 1},
                                {'e': Rational(-364,1), 'm': 3},
                                {'e': Rational(-292,1), 'm': 5},
                                {'e': Rational(41,1), 'm': 7},
                                {'e': Rational(-1,1), 'm': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -9, 'q': [1, 1]},
                                {'m': -7, 'q': [41, 1]},
                                {'m': -5, 'q': [292, 1]},
                                {'m': -3, 'q': [-364, 1]},
                                {'m': -1, 'q': [286, 1]},
                                {'m': 1, 'q': [286, 1]},
                                {'m': 3, 'q': [-364, 1]},
                                {'m': 5, 'q': [292, 1]},
                                {'m': 7, 'q': [41, 1]},
                                {'m': 9, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(5,1), 'm': -8},
                                {'e': Rational(-84,1), 'm': -4},
                                {'e': Rational(286,1), 'm': 0},
                                {'e': Rational(-84,1), 'm': 4},
                                {'e': Rational(5,1), 'm': 8}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [
                                {'m': -9, 'q': [1, 1]},
                                {'m': -5, 'q': [-15, 1]},
                                {'m': -3, 'q': [77, 1]},
                                {'m': -1, 'q': [-165, 1]},
                                {'m': 1, 'q': [165, 1]},
                                {'m': 3, 'q': [-77, 1]},
                                {'m': 5, 'q': [15, 1]},
                                {'m': 9, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(-15,1), 'm': -5},
                                {'e': Rational(-77,1), 'm': -3},
                                {'e': Rational(-165,1), 'm': -1},
                                {'e': Rational(-165,1), 'm': 1},
                                {'e': Rational(-77,1), 'm': 3},
                                {'e': Rational(-15,1), 'm': 5},
                                {'e': Rational(1,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [1, 1]},
                                {'m': -2, 'q': [63, 1]},
                                {'m': 2, 'q': [63, 1]},
                                {'m': 6, 'q': [1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [
                                {'m': -9, 'q': [1, 1]},
                                {'m': -7, 'q': [167, 1]},
                                {'m': -5, 'q': [820, 1]},
                                {'m': -3, 'q': [-1092, 1]},
                                {'m': -1, 'q': [-2002, 1]},
                                {'m': 1, 'q': [2002, 1]},
                                {'m': 3, 'q': [1092, 1]},
                                {'m': 5, 'q': [-820, 1]},
                                {'m': 7, 'q': [-167, 1]},
                                {'m': 9, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(-167,1), 'm': -7},
                                {'e': Rational(820,1), 'm': -5},
                                {'e': Rational(1092,1), 'm': -3},
                                {'e': Rational(-2002,1), 'm': -1},
                                {'e': Rational(-2002,1), 'm': 1},
                                {'e': Rational(1092,1), 'm': 3},
                                {'e': Rational(820,1), 'm': 5},
                                {'e': Rational(-167,1), 'm': 7},
                                {'e': Rational(1,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [21, 1]},
                                {'m': -2, 'q': [-13, 1]},
                                {'m': 2, 'q': [-13, 1]},
                                {'m': 6, 'q': [21, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': Rational(12,1), 'm': -4},
                                {'e': Rational(-26,1), 'm': 0},
                                {'e': Rational(12,1), 'm': 4},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'A',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'m': -10, 'q': [1, 1]},
                                {'m': -6, 'q': [-19, 1]},
                                {'m': -2, 'q': [-494, 1]},
                                {'m': 2, 'q': [-494, 1]},
                                {'m': 6, 'q': [-19, 1]},
                                {'m': 10, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -10},
                                {'e': (Rational(5,1)*exp(2*pi*I*Rational(1,4))), 'm': -6},
                                {
                                    'e': (Rational(160,1)*exp(2*pi*I*Rational(1,12)) + Rational(-80,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                },
                                {'e': (Rational(250,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {
                                    'e': (Rational(704,1)*exp(2*pi*I*Rational(1,12)) + Rational(-352,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {'e': (Rational(250,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {
                                    'e': (Rational(160,1)*exp(2*pi*I*Rational(1,12)) + Rational(-80,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                },
                                {'e': (Rational(5,1)*exp(2*pi*I*Rational(1,4))), 'm': 6},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 10}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '1E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'm': -10},
                                {'e': Rational(394,1), 'm': -8},
                                {'e': (Rational(1581,1) + Rational(3162,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(-4488,1), 'm': -4},
                                {'e': (Rational(-1326,1) + Rational(-2652,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(9724,1), 'm': 0},
                                {'e': (Rational(-1326,1) + Rational(-2652,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-4488,1), 'm': 4},
                                {'e': (Rational(1581,1) + Rational(3162,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(394,1), 'm': 8},
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'm': 10}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -10},
                                {'e': (Rational(5,1)*exp(2*pi*I*Rational(1,4))), 'm': -6},
                                {
                                    'e': (Rational(-160,1)*exp(2*pi*I*Rational(1,12)) + Rational(80,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                },
                                {'e': (Rational(250,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {
                                    'e': (Rational(-704,1)*exp(2*pi*I*Rational(1,12)) + Rational(352,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {'e': (Rational(250,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {
                                    'e': (Rational(-160,1)*exp(2*pi*I*Rational(1,12)) + Rational(80,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                },
                                {'e': (Rational(5,1)*exp(2*pi*I*Rational(1,4))), 'm': 6},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 10}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': '2E',
                    'dim': 1,
                    'from': {'irrep': 'E', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'm': -10},
                                {'e': Rational(-394,1), 'm': -8},
                                {'e': (Rational(1581,1) + Rational(3162,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(4488,1), 'm': -4},
                                {'e': (Rational(-1326,1) + Rational(-2652,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-9724,1), 'm': 0},
                                {'e': (Rational(-1326,1) + Rational(-2652,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(4488,1), 'm': 4},
                                {'e': (Rational(1581,1) + Rational(3162,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(-394,1), 'm': 8},
                                {'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))), 'm': 10}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -9, 'q': [1, 1]},
                                {'m': -5, 'q': [-27, 1]},
                                {'m': -3, 'q': [39, 1]},
                                {'m': -1, 'q': [-13, 1]},
                                {'m': 1, 'q': [-13, 1]},
                                {'m': 3, 'q': [39, 1]},
                                {'m': 5, 'q': [-27, 1]},
                                {'m': 9, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -9},
                                {'e': Rational(27,1), 'm': -5},
                                {'e': Rational(39,1), 'm': -3},
                                {'e': Rational(13,1), 'm': -1},
                                {'e': Rational(-13,1), 'm': 1},
                                {'e': Rational(-39,1), 'm': 3},
                                {'e': Rational(-27,1), 'm': 5},
                                {'e': Rational(1,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [1, 1]},
                                {'m': -4, 'q': [-66, 1]},
                                {'m': 4, 'q': [66, 1]},
                                {'m': 8, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'m': -9, 'q': [7, 1]},
                                {'m': -7, 'q': [95, 1]},
                                {'m': -5, 'q': [476, 1]},
                                {'m': -3, 'q': [748, 1]},
                                {'m': -1, 'q': [-1326, 1]},
                                {'m': 1, 'q': [-1326, 1]},
                                {'m': 3, 'q': [748, 1]},
                                {'m': 5, 'q': [476, 1]},
                                {'m': 7, 'q': [95, 1]},
                                {'m': 9, 'q': [7, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-7,1), 'm': -9},
                                {'e': Rational(95,1), 'm': -7},
                                {'e': Rational(-476,1), 'm': -5},
                                {'e': Rational(748,1), 'm': -3},
                                {'e': Rational(1326,1), 'm': -1},
                                {'e': Rational(-1326,1), 'm': 1},
                                {'e': Rational(-748,1), 'm': 3},
                                {'e': Rational(476,1), 'm': 5},
                                {'e': Rational(-95,1), 'm': 7},
                                {'e': Rational(7,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -8, 'q': [11, 1]},
                                {'m': -4, 'q': [34, 1]},
                                {'m': 4, 'q': [-34, 1]},
                                {'m': 8, 'q': [-11, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(-114,1), 'm': -3},
                                {'e': Rational(-95,1), 'm': -1},
                                {'e': Rational(-95,1), 'm': 1},
                                {'e': Rational(-114,1), 'm': 3},
                                {'e': Rational(1,1), 'm': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -9, 'q': [1, 1]},
                                {'m': -3, 'q': [114, 1]},
                                {'m': -1, 'q': [-95, 1]},
                                {'m': 1, 'q': [95, 1]},
                                {'m': 3, 'q': [-114, 1]},
                                {'m': 9, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-13,1), 'm': -10},
                                {'e': Rational(513,1), 'm': -6},
                                {'e': Rational(2622,1), 'm': -2},
                                {'e': Rational(-2622,1), 'm': 2},
                                {'e': Rational(-513,1), 'm': 6},
                                {'e': Rational(13,1), 'm': 10}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(91,1), 'm': -9},
                                {'e': Rational(2399,1), 'm': -7},
                                {'e': Rational(-5576,1), 'm': -3},
                                {'e': Rational(22542,1), 'm': -1},
                                {'e': Rational(22542,1), 'm': 1},
                                {'e': Rational(-5576,1), 'm': 3},
                                {'e': Rational(2399,1), 'm': 7},
                                {'e': Rational(91,1), 'm': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -9, 'q': [91, 1]},
                                {'m': -7, 'q': [-2399, 1]},
                                {'m': -3, 'q': [5576, 1]},
                                {'m': -1, 'q': [22542, 1]},
                                {'m': 1, 'q': [-22542, 1]},
                                {'m': 3, 'q': [-5576, 1]},
                                {'m': 7, 'q': [2399, 1]},
                                {'m': 9, 'q': [-91, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(19,1), 'm': -10},
                                {'e': Rational(2941,1), 'm': -6},
                                {'e': Rational(-3094,1), 'm': -2},
                                {'e': Rational(3094,1), 'm': 2},
                                {'e': Rational(-2941,1), 'm': 6},
                                {'e': Rational(-19,1), 'm': 10}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'T',
                    'dim': 3,
                    'from': {'irrep': 'T2', 'kappa': 3},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(5,1), 'm': -9},
                                {'e': Rational(-35,1), 'm': -7},
                                {'e': Rational(132,1), 'm': -5},
                                {'e': Rational(20,1), 'm': -3},
                                {'e': Rational(390,1), 'm': -1},
                                {'e': Rational(390,1), 'm': 1},
                                {'e': Rational(20,1), 'm': 3},
                                {'e': Rational(132,1), 'm': 5},
                                {'e': Rational(-35,1), 'm': 7},
                                {'e': Rational(5,1), 'm': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -9, 'q': [5, 1]},
                                {'m': -7, 'q': [35, 1]},
                                {'m': -5, 'q': [132, 1]},
                                {'m': -3, 'q': [-20, 1]},
                                {'m': -1, 'q': [390, 1]},
                                {'m': 1, 'q': [-390, 1]},
                                {'m': 3, 'q': [20, 1]},
                                {'m': 5, 'q': [-132, 1]},
                                {'m': 7, 'q': [-35, 1]},
                                {'m': 9, 'q': [-5, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -10},
                                {'e': Rational(-5,1), 'm': -6},
                                {'e': Rational(650,1), 'm': -2},
                                {'e': Rational(-650,1), 'm': 2},
                                {'e': Rational(5,1), 'm': 6},
                                {'e': Rational(-1,1), 'm': 10}
                            ],
                            'mu': 3
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/O#/subduction_basis',
        'full_set': 'rotation/O#/subduction_basis/full_set',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'1E': 0, '2E': 0, 'A': 1, 'T': 0},
            {'1E': 0, '2E': 0, 'A': 0, 'T': 1},
            {'1E': 1, '2E': 1, 'A': 0, 'T': 1},
            {'1E': 0, '2E': 0, 'A': 1, 'T': 2},
            {'1E': 1, '2E': 1, 'A': 1, 'T': 2},
            {'1E': 1, '2E': 1, 'A': 0, 'T': 3},
            {'1E': 1, '2E': 1, 'A': 2, 'T': 3}
        ],
        'u': [
            {'1E': 0, '2E': 0, 'A': 1, 'T': 0},
            {'1E': 0, '2E': 0, 'A': 0, 'T': 1},
            {'1E': 1, '2E': 1, 'A': 0, 'T': 1},
            {'1E': 0, '2E': 0, 'A': 1, 'T': 2},
            {'1E': 1, '2E': 1, 'A': 1, 'T': 2},
            {'1E': 1, '2E': 1, 'A': 0, 'T': 3},
            {'1E': 1, '2E': 1, 'A': 2, 'T': 3}
        ]
    },
    'subduction_o3': 'rotation/T#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/O#/subgroup_lattice',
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
            {'magnetic_type': 'I', 'node': 'n03', 'record': 'rotation/C3#', 'symbol': 'C_3'},
            {
                'magnetic_type': 'III',
                'node': 'n04',
                'record': 'magnetic/C4-C2#',
                'symbol': 'C_4(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {'magnetic_type': 'I', 'node': 'n05', 'record': 'rotation/D2#', 'symbol': 'D_2'},
            {
                'magnetic_type': 'III',
                'node': 'n06',
                'record': 'magnetic/D2-C2#',
                'symbol': 'D_2(C_2)',
                'unitary': {'member': 0, 'node': 'n01'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n07',
                'record': 'magnetic/D3-C3#',
                'symbol': 'D_3(C_3)',
                'unitary': {'member': 0, 'node': 'n03'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n08',
                'record': 'magnetic/D4-D2#',
                'symbol': 'D_4(D_2)',
                'unitary': {'member': 0, 'node': 'n05'}
            },
            {'magnetic_type': 'I', 'node': 'n09', 'record': 'rotation/T#', 'symbol': 'T'},
            {
                'magnetic_type': 'III',
                'node': 'n10',
                'record': 'magnetic/O-T#',
                'symbol': 'O(T)',
                'unitary': {'member': 0, 'node': 'n09'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'A',
            'symmetrized_cube': [{'corepresentation': 'A', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'A', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '1E',
            'symmetrized_cube': [{'corepresentation': 'A', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '2E', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': '2E',
            'symmetrized_cube': [{'corepresentation': 'A', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': '1E', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [{'corepresentation': 'T', 'multiplicity': 1}],
            'corepresentation': 'T',
            'symmetrized_cube': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': 'T', 'multiplicity': 3}
            ],
            'symmetrized_square': [
                {'corepresentation': 'A', 'multiplicity': 1},
                {'corepresentation': '1E', 'multiplicity': 1},
                {'corepresentation': '2E', 'multiplicity': 1},
                {'corepresentation': 'T', 'multiplicity': 1}
            ]
        }
    ],
    'unitary_irreps': 'rotation/T#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 1, '2,1': 0, '2,2': 3, '3,1': 1},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 3, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 1, '2,2': 3, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'A',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 3, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 3, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 1, '2,1': 0, '2,2': 3, '3,1': 1},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 3, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 1, '2,2': 3, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '1E',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 3, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 3, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 1, '2,1': 0, '2,2': 3, '3,1': 1},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 3, '3,1': 2},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 3, '3,1': 2},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 1, '2,1': 1, '2,2': 3, '3,1': 1},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': '2E',
            'series': {
                'axial_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'axial_odd': {'denominator': [2, 3, 4], 'numerator': [1]},
                'polar_even': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar_odd': {'denominator': [2, 3, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 10, '2,1': 5, '2,2': 17, '3,1': 10},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 4, '1,2': 8, '1,3': 13, '2,1': 8, '2,2': 17, '3,1': 13},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 8, '1,3': 13, '2,1': 8, '2,2': 17, '3,1': 13},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 10, '2,1': 8, '2,2': 17, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'T',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 2, 2, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 2, 2, 0, 1]},
                'polar_odd': {'denominator': [1, 2, 4], 'numerator': [1, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 8, '1,3': 10, '2,1': 5, '2,2': 17, '3,1': 10},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 4, '1,2': 8, '1,3': 13, '2,1': 8, '2,2': 17, '3,1': 13},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 8, '1,3': 13, '2,1': 8, '2,2': 17, '3,1': 13},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 10, '2,1': 8, '2,2': 17, '3,1': 10},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 2, 2, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 4], 'numerator': [1, 1, 1]},
                'polar_even': {'denominator': [2, 2, 4], 'numerator': [1, 0, 2, 2, 0, 1]},
                'polar_odd': {'denominator': [1, 2, 4], 'numerator': [1, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 8, '1,2': 21, '1,3': 29, '2,1': 16, '2,2': 43, '3,1': 29},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 11, '1,2': 21, '1,3': 34, '2,1': 21, '2,2': 43, '3,1': 34},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 11, '1,2': 21, '1,3': 34, '2,1': 21, '2,2': 43, '3,1': 34},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 8, '1,2': 16, '1,3': 29, '2,1': 21, '2,2': 43, '3,1': 29},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [2, 3, 4], 'numerator': [3, 2, 6, 3, 6, 2, 3]},
                'axial_odd': {'denominator': [1, 2, 12], 'numerator': [3, 1, 2, 3, 2, 1, 3, 2, 2, 2, 2, 2]},
                'polar_even': {'denominator': [2, 3, 4], 'numerator': [3, 2, 6, 3, 6, 2, 3]},
                'polar_odd': {'denominator': [1, 2, 12], 'numerator': [3, 1, 2, 3, 2, 1, 3, 2, 2, 2, 2, 2]}
            }
        }
    ]
}
