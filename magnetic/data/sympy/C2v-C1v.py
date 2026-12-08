# C2v-C1v (C_2v(C_1v)): data/json/C2v-C1v.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['Ap', 'App'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ap',
                'b': 'Ap',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C1v#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'App',
                'couplings': [
                    {
                        'c': 'App',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C1v#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'App',
                'couplings': [
                    {
                        'c': 'Ap',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/C1v#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(1,1), Rational(1,1)], [Rational(1,1), Rational(-1,1)]],
        'classes': [['E'], ['sv']],
        'rows': [['Ap'], ['App']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'Ap'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'App'
        }
    ],
    'frame': {
        'matrix': [
            [Rational(1,1), Rational(0,1), Rational(0,1)],
            [Rational(0,1), Rational(1,1), Rational(0,1)],
            [Rational(0,1), Rational(0,1), Rational(1,1)]
        ],
        'node': 'n02'
    },
    'fusion': {
        'corepresentations': ['Ap', 'App'],
        'products': [
            {'a': 'Ap', 'b': 'Ap', 'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]},
            {'a': 'Ap', 'b': 'App', 'terms': [{'corepresentation': 'App', 'multiplicity': 1}]},
            {'a': 'App', 'b': 'App', 'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]}
        ]
    },
    'group': {
        'G': 'rotation/C2v#',
        'H': 'rotation/C1v#',
        'abstract_type': 'rotation/C2v#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'B1',
                'jahn': 'aV',
                'properties': ['the toroidal moment'],
                'spaces': ['polar-1']
            },
            {
                'irrep': 'B1',
                'jahn': 'aeV',
                'properties': ['the magnetization'],
                'spaces': ['axial-1']
            },
            {
                'irrep': 'B1',
                'jahn': 'a{V2}',
                'properties': [
                    'the spontaneous Hall effect',
                    'the spontaneous Righi\u2013Leduc effect',
                    'the spontaneous Faraday effect'
                ],
                'spaces': ['axial-1']
            },
            {
                'irrep': 'B1',
                'jahn': 'aeV2',
                'properties': ['the linear magnetoelectric effect'],
                'spaces': ['polar-1', 'axial-2']
            },
            {
                'irrep': 'B1',
                'jahn': 'aV2',
                'properties': [
                    'the electrotoroidic effect',
                    'the spontaneous Nernst effect',
                    'the spontaneous Ettingshausen effect'
                ],
                'spaces': ['polar-2', 'axial-1']
            },
            {
                'irrep': 'B2',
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
                'irrep': 'B2',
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
                'jahn': 'aV{V2}',
                'properties': ['the imaginary part of optical rectification'],
                'spaces': ['polar-1', 'axial-2']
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
        'centralizer': {'normalizer_index': 1, 'symbol': "D_2h1'"},
        'gap_smallgroup_id': 'rotation/C2v#/group/gap_smallgroup_id',
        'hermann_mauguin': "m'm2'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/D2#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)]
                ],
                'record': 'rotation/C2v#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C2v#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'record': 'rotation/C2v#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n02',
        'normalizer': {'index': 4, 'symbol': "D_2h1'"},
        'preimage': 'magnetic-double/2C2v-C1v#',
        'symbol': 'C_2v(C_1v)',
        'symmetry_number': 'rotation/C2v#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/C2v#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'Ap',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'App',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/g/table/0/A1'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/u/table/1/A1'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/g/table/2/A1'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/u/table/3/A1'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/g/table/4/A1'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/u/table/0/A1'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/g/table/1/A1'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/u/table/2/A1'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/g/table/3/A1'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/u/table/4/A1'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/g/table/0/B1'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/u/table/1/B1'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/g/table/2/B1'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/u/table/3/B1'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/g/table/4/B1'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/u/table/0/B1'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/g/table/1/B1'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/u/table/2/B1'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/g/table/3/B1'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/C2v#/subduction_o3/parities/u/table/4/B1'
            }
        ],
        'rings': {
            'axial_even': 'rotation/D2#/invariants',
            'axial_odd': 'rotation/C2v#/invariants',
            'polar_even': 'rotation/C2v#/invariants',
            'polar_odd': 'rotation/C2v#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 2},
                {'a': 1, 'b': 2, 'count': 5},
                {'a': 1, 'b': 3, 'count': 7},
                {'a': 1, 'b': 4, 'count': 12},
                {'a': 1, 'b': 5, 'count': 15},
                {'a': 2, 'b': 1, 'count': 5},
                {'a': 2, 'b': 2, 'count': 12},
                {'a': 2, 'b': 3, 'count': 16},
                {'a': 2, 'b': 4, 'count': 27},
                {'a': 3, 'b': 1, 'count': 7},
                {'a': 3, 'b': 2, 'count': 16},
                {'a': 3, 'b': 3, 'count': 24},
                {'a': 4, 'b': 1, 'count': 12},
                {'a': 4, 'b': 2, 'count': 27},
                {'a': 5, 'b': 1, 'count': 15}
            ],
            'kinds': ['polar_even', 'axial_odd'],
            'polynomials': [
                {
                    'a': 1,
                    'b': 1,
                    'basis': [{'0,1,0;0,0,1': Rational(1,1)}, {'0,0,1;0,1,0': Rational(1,1)}]
                },
                {
                    'a': 1,
                    'b': 2,
                    'basis': [
                        {'1,0,0;1,0,1': Rational(1,1)},
                        {'0,1,0;0,1,1': Rational(1,1)},
                        {'0,0,1;2,0,0': Rational(1,1)},
                        {'0,0,1;0,2,0': Rational(1,1)},
                        {'0,0,1;0,0,2': Rational(1,1)}
                    ]
                },
                {
                    'a': 1,
                    'b': 3,
                    'basis': [
                        {'1,0,0;1,1,1': Rational(1,1)},
                        {'0,1,0;2,0,1': Rational(1,1)},
                        {'0,1,0;0,2,1': Rational(1,1)},
                        {'0,1,0;0,0,3': Rational(1,1)},
                        {'0,0,1;2,1,0': Rational(1,1)},
                        {'0,0,1;0,3,0': Rational(1,1)},
                        {'0,0,1;0,1,2': Rational(1,1)}
                    ]
                },
                {
                    'a': 2,
                    'b': 1,
                    'basis': [
                        {'2,0,0;0,1,0': Rational(1,1)},
                        {'1,1,0;1,0,0': Rational(1,1)},
                        {'0,2,0;0,1,0': Rational(1,1)},
                        {'0,1,1;0,0,1': Rational(1,1)},
                        {'0,0,2;0,1,0': Rational(1,1)}
                    ]
                },
                'rotation/C2v#/invariants/vector_pairs/1/polynomials/4',
                {
                    'a': 3,
                    'b': 1,
                    'basis': [
                        {'2,1,0;0,0,1': Rational(1,1)},
                        {'2,0,1;0,1,0': Rational(1,1)},
                        {'1,1,1;1,0,0': Rational(1,1)},
                        {'0,3,0;0,0,1': Rational(1,1)},
                        {'0,2,1;0,1,0': Rational(1,1)},
                        {'0,1,2;0,0,1': Rational(1,1)},
                        {'0,0,3;0,1,0': Rational(1,1)}
                    ]
                }
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/C2v#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/C2v#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 2},
                    {'a': 1, 'b': 2, 'count': 5},
                    {'a': 1, 'b': 3, 'count': 7},
                    {'a': 1, 'b': 4, 'count': 12},
                    {'a': 1, 'b': 5, 'count': 15},
                    {'a': 2, 'b': 1, 'count': 5},
                    {'a': 2, 'b': 2, 'count': 12},
                    {'a': 2, 'b': 3, 'count': 16},
                    {'a': 2, 'b': 4, 'count': 27},
                    {'a': 3, 'b': 1, 'count': 7},
                    {'a': 3, 'b': 2, 'count': 16},
                    {'a': 3, 'b': 3, 'count': 24},
                    {'a': 4, 'b': 1, 'count': 12},
                    {'a': 4, 'b': 2, 'count': 27},
                    {'a': 5, 'b': 1, 'count': 15}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'1,0,0;0,0,1': Rational(1,1)}, {'0,0,1;1,0,0': Rational(1,1)}]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'1,0,0;1,0,1': Rational(1,1)},
                            {'0,1,0;0,1,1': Rational(1,1)},
                            {'0,0,1;2,0,0': Rational(1,1)},
                            {'0,0,1;0,2,0': Rational(1,1)},
                            {'0,0,1;0,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'1,0,0;2,0,1': Rational(1,1)},
                            {'1,0,0;0,2,1': Rational(1,1)},
                            {'1,0,0;0,0,3': Rational(1,1)},
                            {'0,1,0;1,1,1': Rational(1,1)},
                            {'0,0,1;3,0,0': Rational(1,1)},
                            {'0,0,1;1,2,0': Rational(1,1)},
                            {'0,0,1;1,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'2,0,0;1,0,0': Rational(1,1)},
                            {'1,1,0;0,1,0': Rational(1,1)},
                            {'1,0,1;0,0,1': Rational(1,1)},
                            {'0,2,0;1,0,0': Rational(1,1)},
                            {'0,0,2;1,0,0': Rational(1,1)}
                        ]
                    },
                    'rotation/C2v#/invariants/vector_pairs/0/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'3,0,0;0,0,1': Rational(1,1)},
                            {'2,0,1;1,0,0': Rational(1,1)},
                            {'1,2,0;0,0,1': Rational(1,1)},
                            {'1,1,1;0,1,0': Rational(1,1)},
                            {'1,0,2;0,0,1': Rational(1,1)},
                            {'0,2,1;1,0,0': Rational(1,1)},
                            {'0,0,3;1,0,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/C2v#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/C2v#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/C2v#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'1,0,0;1,0,0': Rational(1,1)},
                            {'0,1,0;0,1,0': Rational(1,1)},
                            {'0,0,1;0,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'1,0,0;2,0,0': Rational(1,1)},
                            {'1,0,0;0,2,0': Rational(1,1)},
                            {'1,0,0;0,0,2': Rational(1,1)},
                            {'0,1,0;1,1,0': Rational(1,1)},
                            {'0,0,1;1,0,1': Rational(1,1)}
                        ]
                    },
                    'rotation/C2v#/invariants/vector_pairs/0/polynomials/2',
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'2,0,0;1,0,0': Rational(1,1)},
                            {'1,1,0;0,1,0': Rational(1,1)},
                            {'1,0,1;0,0,1': Rational(1,1)},
                            {'0,2,0;1,0,0': Rational(1,1)},
                            {'0,0,2;1,0,0': Rational(1,1)}
                        ]
                    },
                    'rotation/C2v#/invariants/vector_pairs/0/polynomials/4',
                    'rotation/C2v#/invariants/vector_pairs/0/polynomials/5'
                ]
            },
            {
                'counts': 'rotation/C2v#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'0,1,0;0,0,1': Rational(1,1)}, {'0,0,1;0,1,0': Rational(1,1)}]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'1,0,0;2,0,0': Rational(1,1)},
                            {'1,0,0;0,2,0': Rational(1,1)},
                            {'1,0,0;0,0,2': Rational(1,1)},
                            {'0,1,0;1,1,0': Rational(1,1)},
                            {'0,0,1;1,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'1,0,0;1,1,1': Rational(1,1)},
                            {'0,1,0;2,0,1': Rational(1,1)},
                            {'0,1,0;0,2,1': Rational(1,1)},
                            {'0,1,0;0,0,3': Rational(1,1)},
                            {'0,0,1;2,1,0': Rational(1,1)},
                            {'0,0,1;0,3,0': Rational(1,1)},
                            {'0,0,1;0,1,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'1,1,0;0,0,1': Rational(1,1)},
                            {'1,0,1;0,1,0': Rational(1,1)},
                            {'0,1,1;1,0,0': Rational(1,1)}
                        ]
                    },
                    'rotation/C2v#/invariants/vector_pairs/1/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'2,1,0;0,0,1': Rational(1,1)},
                            {'2,0,1;0,1,0': Rational(1,1)},
                            {'1,1,1;1,0,0': Rational(1,1)},
                            {'0,3,0;0,0,1': Rational(1,1)},
                            {'0,2,1;0,1,0': Rational(1,1)},
                            {'0,1,2;0,0,1': Rational(1,1)},
                            {'0,0,3;0,1,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 2},
                    {'a': 1, 'b': 2, 'count': 5},
                    {'a': 1, 'b': 3, 'count': 7},
                    {'a': 1, 'b': 4, 'count': 12},
                    {'a': 1, 'b': 5, 'count': 15},
                    {'a': 2, 'b': 1, 'count': 5},
                    {'a': 2, 'b': 2, 'count': 12},
                    {'a': 2, 'b': 3, 'count': 16},
                    {'a': 2, 'b': 4, 'count': 27},
                    {'a': 3, 'b': 1, 'count': 7},
                    {'a': 3, 'b': 2, 'count': 16},
                    {'a': 3, 'b': 3, 'count': 24},
                    {'a': 4, 'b': 1, 'count': 12},
                    {'a': 4, 'b': 2, 'count': 27},
                    {'a': 5, 'b': 1, 'count': 15}
                ],
                'kinds': ['polar_odd', 'axial_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'1,0,0;0,1,0': Rational(1,1)}, {'0,1,0;1,0,0': Rational(1,1)}]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'1,0,0;2,0,0': Rational(1,1)},
                            {'1,0,0;0,2,0': Rational(1,1)},
                            {'1,0,0;0,0,2': Rational(1,1)},
                            {'0,1,0;1,1,0': Rational(1,1)},
                            {'0,0,1;1,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'1,0,0;2,1,0': Rational(1,1)},
                            {'1,0,0;0,3,0': Rational(1,1)},
                            {'1,0,0;0,1,2': Rational(1,1)},
                            {'0,1,0;3,0,0': Rational(1,1)},
                            {'0,1,0;1,2,0': Rational(1,1)},
                            {'0,1,0;1,0,2': Rational(1,1)},
                            {'0,0,1;1,1,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'2,0,0;0,1,0': Rational(1,1)},
                            {'1,1,0;1,0,0': Rational(1,1)},
                            {'0,2,0;0,1,0': Rational(1,1)},
                            {'0,1,1;0,0,1': Rational(1,1)},
                            {'0,0,2;0,1,0': Rational(1,1)}
                        ]
                    },
                    'rotation/C2v#/invariants/vector_pairs/1/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'3,0,0;0,1,0': Rational(1,1)},
                            {'2,1,0;1,0,0': Rational(1,1)},
                            {'1,2,0;0,1,0': Rational(1,1)},
                            {'1,1,1;0,0,1': Rational(1,1)},
                            {'1,0,2;0,1,0': Rational(1,1)},
                            {'0,3,0;1,0,0': Rational(1,1)},
                            {'0,1,2;1,0,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/C2v#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/C2v#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 2},
                    {'a': 1, 'b': 2, 'count': 3},
                    {'a': 1, 'b': 3, 'count': 7},
                    {'a': 1, 'b': 4, 'count': 9},
                    {'a': 1, 'b': 5, 'count': 15},
                    {'a': 2, 'b': 1, 'count': 5},
                    {'a': 2, 'b': 2, 'count': 12},
                    {'a': 2, 'b': 3, 'count': 16},
                    {'a': 2, 'b': 4, 'count': 27},
                    {'a': 3, 'b': 1, 'count': 7},
                    {'a': 3, 'b': 2, 'count': 12},
                    {'a': 3, 'b': 3, 'count': 24},
                    {'a': 4, 'b': 1, 'count': 12},
                    {'a': 4, 'b': 2, 'count': 27},
                    {'a': 5, 'b': 1, 'count': 15}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [{'1,0,0;0,0,1': Rational(1,1)}, {'0,0,1;1,0,0': Rational(1,1)}]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'1,0,0;0,1,1': Rational(1,1)},
                            {'0,1,0;1,0,1': Rational(1,1)},
                            {'0,0,1;1,1,0': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'1,0,0;2,0,1': Rational(1,1)},
                            {'1,0,0;0,2,1': Rational(1,1)},
                            {'1,0,0;0,0,3': Rational(1,1)},
                            {'0,1,0;1,1,1': Rational(1,1)},
                            {'0,0,1;3,0,0': Rational(1,1)},
                            {'0,0,1;1,2,0': Rational(1,1)},
                            {'0,0,1;1,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'2,0,0;0,1,0': Rational(1,1)},
                            {'1,1,0;1,0,0': Rational(1,1)},
                            {'0,2,0;0,1,0': Rational(1,1)},
                            {'0,1,1;0,0,1': Rational(1,1)},
                            {'0,0,2;0,1,0': Rational(1,1)}
                        ]
                    },
                    'rotation/C2v#/invariants/vector_pairs/2/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'3,0,0;0,0,1': Rational(1,1)},
                            {'2,0,1;1,0,0': Rational(1,1)},
                            {'1,2,0;0,0,1': Rational(1,1)},
                            {'1,1,1;0,1,0': Rational(1,1)},
                            {'1,0,2;0,0,1': Rational(1,1)},
                            {'0,2,1;1,0,0': Rational(1,1)},
                            {'0,0,3;1,0,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/C2v#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'1,0,0;1,0,0': Rational(1,1)},
                            {'0,1,0;0,1,0': Rational(1,1)},
                            {'0,0,1;0,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'1,0,0;1,1,0': Rational(1,1)},
                            {'0,1,0;2,0,0': Rational(1,1)},
                            {'0,1,0;0,2,0': Rational(1,1)},
                            {'0,1,0;0,0,2': Rational(1,1)},
                            {'0,0,1;0,1,1': Rational(1,1)}
                        ]
                    },
                    'rotation/C2v#/invariants/vector_pairs/2/polynomials/2',
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'2,0,0;0,1,0': Rational(1,1)},
                            {'1,1,0;1,0,0': Rational(1,1)},
                            {'0,2,0;0,1,0': Rational(1,1)},
                            {'0,1,1;0,0,1': Rational(1,1)},
                            {'0,0,2;0,1,0': Rational(1,1)}
                        ]
                    },
                    'rotation/C2v#/invariants/vector_pairs/2/polynomials/4',
                    'rotation/C2v#/invariants/vector_pairs/2/polynomials/5'
                ]
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/C2v-C1v.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Ap',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 2, 3]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 2]},
                    'magnetic': {'count': [0, 1, 1, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 2, 2]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [0, 0, 1]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 1]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'App',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 1, 2, 2, 3]},
                    'electric-toroidal': {'count': [0, 0, 1, 1, 2]},
                    'magnetic': {'count': [0, 1, 1, 2, 2]},
                    'magnetic-toroidal': {'count': [0, 1, 1, 2, 2]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [1]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [0, 0, 1]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [0, 1]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [0, 1]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 4},
                        {'irrep': 'A2', 'multiplicity': 2},
                        {'irrep': 'B1', 'multiplicity': 1},
                        {'irrep': 'B2', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 8,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [4, 7, 13, 16, 22]},
                    'electric-toroidal': {'count': [2, 5, 11, 14, 20]},
                    'magnetic': {'count': [2, 8, 11, 17, 20]},
                    'magnetic-toroidal': {'count': [1, 7, 10, 16, 19]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [4, 3, 2]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [2, 3, 4]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [2, 6, 1]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [1, 6, 2]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 9},
                        {'irrep': 'A2', 'multiplicity': 6},
                        {'irrep': 'B1', 'multiplicity': 4},
                        {'irrep': 'B2', 'multiplicity': 6}
                    ]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 21,
                    'splits_first_order': {
                        'electric': [0, 1, 2],
                        'electric-toroidal': [0, 1, 2],
                        'magnetic': [0, 1, 2],
                        'magnetic-toroidal': [0, 1, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [9, 19, 34, 44, 59]},
                    'electric-toroidal': {'count': [6, 16, 31, 41, 56]},
                    'magnetic': {'count': [6, 21, 31, 46, 56]},
                    'magnetic-toroidal': {'count': [4, 19, 29, 44, 54]}
                },
                'series': {
                    'electric': {'denominator': [1, 2], 'numerator': [9, 10, 6]},
                    'electric-toroidal': {'denominator': [1, 2], 'numerator': [6, 10, 9]},
                    'magnetic': {'denominator': [1, 2], 'numerator': [6, 15, 4]},
                    'magnetic-toroidal': {'denominator': [1, 2], 'numerator': [4, 15, 6]}
                }
            }
        ]
    },
    'level_operators': [],
    'orbifold': {
        'G': 'rotation/C2v#/orbifold',
        'H': 'rotation/C1v#/orbifold',
        'images': {
            'axial_even': 'rotation/D2#/orbifold',
            'axial_odd': 'rotation/C2v#/orbifold',
            'polar_even': 'rotation/C2v#/orbifold',
            'polar_odd': 'rotation/C2v#/orbifold'
        }
    },
    'permutation_representations': 'rotation/C2v#/permutation_representations',
    'representative': 1,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C2', 'elements': [1], 'sign': -1},
        {'class': 'sv', 'elements': [2], 'sign': 1},
        {'class': 'sd', 'elements': [3], 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Ap',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A1',
            'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'App',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'A2',
            'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Ap',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B1',
            'terms': [{'corepresentation': 'Ap', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'App',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'B2',
            'terms': [{'corepresentation': 'App', 'multiplicity': 1}]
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
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 1,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'J': 2,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 2},
                    'kappa': 4,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 2},
                    'kappa': 5,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'J': 4,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 2},
                    'kappa': 5,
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
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 3},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 2},
                    'kappa': 2,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 2},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 3},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 2},
                    'kappa': 6,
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
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 3},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'J': 6,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 3},
                    'kappa': 3,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 3},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 2},
                    'kappa': 6,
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
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 3},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 4},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'m': 7, 'q': [1, 1]}, {'m': -7, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 2},
                    'kappa': 2,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 3},
                    'kappa': 3,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 3},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 4},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 2},
                    'kappa': 7,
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
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 3},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 4},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'m': 7, 'q': [1, 1]}, {'m': -7, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'J': 8,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 3},
                    'kappa': 3,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 2},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 3},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 4},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 2},
                    'kappa': 7,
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
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 3},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 4},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'m': 7, 'q': [1, 1]}, {'m': -7, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 5},
                    'kappa': 10,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 2},
                    'kappa': 2,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 3},
                    'kappa': 3,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 4},
                    'kappa': 4,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 2},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 3},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 4},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 5},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 9}, {'e': Rational(1,1), 'm': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'A1', 'kappa': 6},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 10}, {'e': Rational(1,1), 'm': -10}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 1},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 2},
                    'kappa': 8,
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
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 3},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 4},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'m': 7, 'q': [1, 1]}, {'m': -7, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ap',
                    'dim': 1,
                    'from': {'irrep': 'B1', 'kappa': 5},
                    'kappa': 11,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 1},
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
                    'J': 10,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 3},
                    'kappa': 3,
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
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'A2', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'m': 10, 'q': [1, 1]}, {'m': -10, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 1},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 2},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 3},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 4},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'App',
                    'dim': 1,
                    'from': {'irrep': 'B2', 'kappa': 5},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 9}, {'e': Rational(1,1), 'm': -9}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/C2v#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'Ap': 1, 'App': 0},
            {'Ap': 1, 'App': 2},
            {'Ap': 3, 'App': 2},
            {'Ap': 3, 'App': 4},
            {'Ap': 5, 'App': 4},
            {'Ap': 5, 'App': 6},
            {'Ap': 7, 'App': 6}
        ],
        'u': [
            {'Ap': 0, 'App': 1},
            {'Ap': 2, 'App': 1},
            {'Ap': 2, 'App': 3},
            {'Ap': 4, 'App': 3},
            {'Ap': 4, 'App': 5},
            {'Ap': 6, 'App': 5},
            {'Ap': 6, 'App': 7}
        ]
    },
    'subduction_o3': 'rotation/C1v#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/C2v#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {
                'magnetic_type': 'III',
                'node': 'n01',
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n02', 'record': 'rotation/C1v#', 'symbol': 'C_1v'},
            {
                'magnetic_type': 'III',
                'node': 'n03',
                'record': 'magnetic/C1v-C1#',
                'symbol': 'C_1v(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {
                'magnetic_type': 'III',
                'node': 'n04',
                'record': 'magnetic/C2v-C1v#',
                'symbol': 'C_2v(C_1v)',
                'unitary': {'member': 0, 'node': 'n02'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'Ap',
            'symmetrized_cube': [{'corepresentation': 'Ap', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'App',
            'symmetrized_cube': [{'corepresentation': 'App', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ap', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'rotation/C1v#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 5, '2,2': 12, '3,1': 7},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 5, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 5, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Ap',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 5, '2,2': 12, '3,1': 7},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 9, '2,1': 5, '2,2': 12, '3,1': 9},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 5, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 2, '1,2': 5, '1,3': 7, '2,1': 5, '2,2': 12, '3,1': 7},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'App',
            'series': {
                'axial_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 0, 1]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [1]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 20, '1,2': 43, '1,3': 67, '2,1': 41, '2,2': 88, '3,1': 67},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 22, '1,2': 43, '1,3': 71, '2,1': 43, '2,2': 88, '3,1': 71},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 20, '1,2': 41, '1,3': 67, '2,1': 43, '2,2': 88, '3,1': 67},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 19, '1,2': 41, '1,3': 65, '2,1': 41, '2,2': 88, '3,1': 65},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [4, 1, 4]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [4, 4, 1]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [4, 3, 2]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [4, 3, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 56, '1,2': 117, '1,3': 187, '2,1': 113, '2,2': 236, '3,1': 187},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 59, '1,2': 117, '1,3': 193, '2,1': 117, '2,2': 236, '3,1': 193},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 56, '1,2': 113, '1,3': 187, '2,1': 117, '2,2': 236, '3,1': 187},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 54, '1,2': 113, '1,3': 183, '2,1': 113, '2,2': 236, '3,1': 183},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [9, 7, 9]},
                'axial_odd': {'denominator': [1, 2, 2], 'numerator': [9, 12, 4]},
                'polar_even': {'denominator': [1, 2, 2], 'numerator': [9, 10, 6]},
                'polar_odd': {'denominator': [1, 2, 2], 'numerator': [9, 10, 6]}
            }
        }
    ]
}
