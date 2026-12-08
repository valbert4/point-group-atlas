# D1d-S2 (D_1d(S_2)): data/json/D1d-S2.json as a Python dict of SymPy values.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
from sympy import I, Rational, S, exp, pi

o3m = {
    'clebsch_gordan': {
        'corepresentations': ['Ag', 'Au'],
        'kind': 'table',
        'products': [
            {
                'a': 'Ag',
                'b': 'Ag',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S2#/clebsch_gordan/products/0/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ag',
                'b': 'Au',
                'couplings': [
                    {
                        'c': 'Au',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S2#/clebsch_gordan/products/1/couplings/0',
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Au',
                'b': 'Au',
                'couplings': [
                    {
                        'c': 'Ag',
                        'kappa': 1,
                        'phase': '1',
                        'pointer': 'rotation/S2#/clebsch_gordan/products/2/couplings/0',
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'corepresentation_table': {
        'characters': [[Rational(1,1), Rational(1,1)], [Rational(1,1), Rational(-1,1)]],
        'classes': [['E'], ['i']],
        'rows': [['Ag'], ['Au']]
    },
    'corepresentations': [
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'Ag'
        },
        {
            'N': {'N': Rational(1,1), 'matrix': [[Rational(1,1)]]},
            'case': 'a',
            'indicator': 1,
            'irrep': 'Au'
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
        'corepresentations': ['Ag', 'Au'],
        'products': [
            {'a': 'Ag', 'b': 'Ag', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]},
            {'a': 'Ag', 'b': 'Au', 'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]},
            {'a': 'Au', 'b': 'Au', 'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]}
        ]
    },
    'group': {
        'G': 'rotation/D1d#',
        'H': 'rotation/S2#',
        'abstract_type': 'rotation/D1d#/group/abstract_type',
        'allowed_properties': [
            {
                'irrep': 'Bg',
                'jahn': 'aeV',
                'properties': ['the magnetization'],
                'spaces': ['axial-1']
            },
            {
                'irrep': 'Bg',
                'jahn': 'a{V2}',
                'properties': [
                    'the spontaneous Hall effect',
                    'the spontaneous Righi\u2013Leduc effect',
                    'the spontaneous Faraday effect'
                ],
                'spaces': ['axial-1']
            },
            {
                'irrep': 'Bg',
                'jahn': 'aV2',
                'properties': [
                    'the electrotoroidic effect',
                    'the spontaneous Nernst effect',
                    'the spontaneous Ettingshausen effect'
                ],
                'spaces': ['polar-2', 'axial-1']
            },
            {
                'irrep': 'Bu',
                'jahn': 'aeV[V2]',
                'properties': [
                    'piezomagnetism',
                    'the real part of second-harmonic generation by a magnetic dipole',
                    'the magnetoelectric effect quadratic in the electric field'
                ],
                'spaces': ['piezoelectric']
            },
            {
                'irrep': 'Bg',
                'jahn': 'ae[V2]V',
                'properties': ['linear magnetoresistance', 'the magneto-optic Kerr effect'],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'Bu',
                'jahn': 'aeV3',
                'properties': [
                    'the linear magneto-Seebeck effect',
                    'the linear magneto-Peltier effect',
                    'the real part of the second-order susceptibility of a magnetic dipole'
                ],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'irrep': 'Bg',
                'jahn': 'a{V2}[V2]',
                'properties': [
                    'the quadratic anomalous Hall effect',
                    'the quadratic magneto-optic Kerr effect',
                    'nonmutual optical activity'
                ],
                'spaces': ['electrogyration']
            },
            {
                'irrep': 'Bg',
                'jahn': 'aV4',
                'properties': ['the imaginary part of the third-order susceptibility'],
                'spaces': ['polar-2', 'axial-1', 'electrogyration', 'electrogyration', 'photoelastic']
            },
            {
                'irrep': 'Bg',
                'jahn': 'aV2[V2]',
                'properties': [
                    'the imaginary part of second-harmonic generation induced by an electric field'
                ],
                'spaces': ['electrogyration', 'photoelastic']
            },
            {
                'irrep': 'Bg',
                'jahn': 'aV[V3]',
                'properties': ['the imaginary part of third-harmonic generation'],
                'spaces': ['third-harmonic']
            }
        ],
        'antiunitary_character': 'Bg',
        'centralizer': {'normalizer_index': 1, 'symbol': "D_infh1'"},
        'gap_smallgroup_id': 'rotation/D1d#/group/gap_smallgroup_id',
        'hermann_mauguin': "2'/m'",
        'images': {
            'axial_even': {
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'record': 'rotation/C2#'
            },
            'axial_odd': {
                'matrix': [
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'record': 'rotation/C1v#'
            },
            'polar_even': {
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'record': 'rotation/C2h#'
            },
            'polar_odd': {
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'record': 'rotation/C2h#'
            }
        },
        'magnetic_type': 'III',
        'node': 'n02',
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': "D_infh1'"},
        'preimage': 'magnetic-double/2D1d-S2#',
        'symbol': 'D_1d(S_2)',
        'symmetry_number': 'rotation/D1d#/group/symmetry_number'
    },
    'invariants': {
        'bases': 'rotation/D1d#/subduction_basis',
        'corepresentations': [
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'Ag',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '1'}], 'degree': 1}],
                'hilbert_series': {'denominator': [1], 'numerator': [1]}
            },
            {
                'case': 'a',
                'complete': True,
                'corepresentation': 'Au',
                'dim': 1,
                'generators': [{'components': [{'e': Rational(1,1), 'exponents': '2'}], 'degree': 2}],
                'hilbert_series': {'denominator': [2], 'numerator': [1]}
            }
        ],
        'multipoles': [
            {
                'J': 0,
                'kind': 'electric',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/g/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/u/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/g/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/u/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/g/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/u/table/0/Ag'
            },
            {
                'J': 1,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/g/table/1/Ag'
            },
            {
                'J': 2,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/u/table/2/Ag'
            },
            {
                'J': 3,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/g/table/3/Ag'
            },
            {
                'J': 4,
                'kind': 'electric-toroidal',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/u/table/4/Ag'
            },
            {
                'J': 0,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/g/table/0/Bg'
            },
            {
                'J': 1,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/u/table/1/Bg'
            },
            {
                'J': 2,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/g/table/2/Bg'
            },
            {
                'J': 3,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/u/table/3/Bg'
            },
            {
                'J': 4,
                'kind': 'magnetic-toroidal',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/g/table/4/Bg'
            },
            {
                'J': 0,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/u/table/0/Bg'
            },
            {
                'J': 1,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/g/table/1/Bg'
            },
            {
                'J': 2,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/u/table/2/Bg'
            },
            {
                'J': 3,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/g/table/3/Bg'
            },
            {
                'J': 4,
                'kind': 'magnetic',
                'multiplicity': 'rotation/D1d#/subduction_o3/parities/u/table/4/Bg'
            }
        ],
        'rings': {
            'axial_even': 'rotation/C2#/invariants',
            'axial_odd': 'rotation/C1v#/invariants',
            'polar_even': 'rotation/C2h#/invariants',
            'polar_odd': 'rotation/C2h#/invariants'
        },
        'two_vectors': {
            'counts': [
                {'a': 1, 'b': 1, 'count': 0},
                {'a': 1, 'b': 2, 'count': 0},
                {'a': 1, 'b': 3, 'count': 0},
                {'a': 1, 'b': 4, 'count': 0},
                {'a': 1, 'b': 5, 'count': 0},
                {'a': 2, 'b': 1, 'count': 10},
                {'a': 2, 'b': 2, 'count': 20},
                {'a': 2, 'b': 3, 'count': 32},
                {'a': 2, 'b': 4, 'count': 48},
                {'a': 3, 'b': 1, 'count': 0},
                {'a': 3, 'b': 2, 'count': 0},
                {'a': 3, 'b': 3, 'count': 0},
                {'a': 4, 'b': 1, 'count': 24},
                {'a': 4, 'b': 2, 'count': 48},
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
                        {'2,0,0;0,1,0': Rational(1,1)},
                        {'2,0,0;0,0,1': Rational(1,1)},
                        {'1,1,0;1,0,0': Rational(1,1)},
                        {'1,0,1;1,0,0': Rational(1,1)},
                        {'0,2,0;0,1,0': Rational(1,1)},
                        {'0,2,0;0,0,1': Rational(1,1)},
                        {'0,1,1;0,1,0': Rational(1,1)},
                        {'0,1,1;0,0,1': Rational(1,1)},
                        {'0,0,2;0,1,0': Rational(1,1)},
                        {'0,0,2;0,0,1': Rational(1,1)}
                    ]
                },
                'rotation/D1d#/invariants/vector_pairs/1/polynomials/4',
                {'a': 3, 'b': 1, 'basis': []}
            ]
        },
        'vector_pairs': [
            {
                'counts': 'rotation/D1d#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_even', 'polar_even'],
                'polynomials': 'rotation/D1d#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 4},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 14},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 30},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 20},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 48},
                    {'a': 3, 'b': 1, 'count': 14},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 48},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 48},
                    {'a': 5, 'b': 1, 'count': 30}
                ],
                'kinds': ['polar_even', 'polar_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'1,0,0;0,1,0': Rational(1,1)},
                            {'1,0,0;0,0,1': Rational(1,1)},
                            {'0,1,0;1,0,0': Rational(1,1)},
                            {'0,0,1;1,0,0': Rational(1,1)}
                        ]
                    },
                    {'a': 1, 'b': 2, 'basis': []},
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'1,0,0;2,1,0': Rational(1,1)},
                            {'1,0,0;2,0,1': Rational(1,1)},
                            {'1,0,0;0,3,0': Rational(1,1)},
                            {'1,0,0;0,2,1': Rational(1,1)},
                            {'1,0,0;0,1,2': Rational(1,1)},
                            {'1,0,0;0,0,3': Rational(1,1)},
                            {'0,1,0;3,0,0': Rational(1,1)},
                            {'0,1,0;1,2,0': Rational(1,1)},
                            {'0,1,0;1,1,1': Rational(1,1)},
                            {'0,1,0;1,0,2': Rational(1,1)},
                            {'0,0,1;3,0,0': Rational(1,1)},
                            {'0,0,1;1,2,0': Rational(1,1)},
                            {'0,0,1;1,1,1': Rational(1,1)},
                            {'0,0,1;1,0,2': Rational(1,1)}
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    'rotation/D1d#/invariants/vector_pairs/0/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'3,0,0;0,1,0': Rational(1,1)},
                            {'3,0,0;0,0,1': Rational(1,1)},
                            {'2,1,0;1,0,0': Rational(1,1)},
                            {'2,0,1;1,0,0': Rational(1,1)},
                            {'1,2,0;0,1,0': Rational(1,1)},
                            {'1,2,0;0,0,1': Rational(1,1)},
                            {'1,1,1;0,1,0': Rational(1,1)},
                            {'1,1,1;0,0,1': Rational(1,1)},
                            {'1,0,2;0,1,0': Rational(1,1)},
                            {'1,0,2;0,0,1': Rational(1,1)},
                            {'0,3,0;1,0,0': Rational(1,1)},
                            {'0,2,1;1,0,0': Rational(1,1)},
                            {'0,1,2;1,0,0': Rational(1,1)},
                            {'0,0,3;1,0,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/D1d#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_even', 'axial_even'],
                'polynomials': 'rotation/D1d#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': 'rotation/D1d#/invariants/vector_pairs/0/counts',
                'kinds': ['polar_odd', 'polar_odd'],
                'polynomials': 'rotation/D1d#/invariants/vector_pairs/0/polynomials'
            },
            {
                'counts': 'rotation/D1d#/invariants/vector_pairs/1/counts',
                'kinds': ['polar_odd', 'axial_even'],
                'polynomials': 'rotation/D1d#/invariants/vector_pairs/1/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 10},
                    {'a': 2, 'b': 2, 'count': 20},
                    {'a': 2, 'b': 3, 'count': 32},
                    {'a': 2, 'b': 4, 'count': 48},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 24},
                    {'a': 4, 'b': 2, 'count': 48},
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
                            {'2,0,0;0,1,0': Rational(1,1)},
                            {'2,0,0;0,0,1': Rational(1,1)},
                            {'1,1,0;1,0,0': Rational(1,1)},
                            {'1,0,1;1,0,0': Rational(1,1)},
                            {'0,2,0;0,1,0': Rational(1,1)},
                            {'0,2,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1)},
                            {'0,1,1;0,0,1': Rational(1,1)},
                            {'0,0,2;0,1,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    'rotation/D1d#/invariants/vector_pairs/1/polynomials/4',
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': 'rotation/D1d#/invariants/vector_pairs/2/counts',
                'kinds': ['axial_even', 'axial_even'],
                'polynomials': 'rotation/D1d#/invariants/vector_pairs/2/polynomials'
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 4},
                    {'a': 1, 'b': 2, 'count': 8},
                    {'a': 1, 'b': 3, 'count': 14},
                    {'a': 1, 'b': 4, 'count': 21},
                    {'a': 1, 'b': 5, 'count': 30},
                    {'a': 2, 'b': 1, 'count': 10},
                    {'a': 2, 'b': 2, 'count': 20},
                    {'a': 2, 'b': 3, 'count': 32},
                    {'a': 2, 'b': 4, 'count': 48},
                    {'a': 3, 'b': 1, 'count': 14},
                    {'a': 3, 'b': 2, 'count': 28},
                    {'a': 3, 'b': 3, 'count': 48},
                    {'a': 4, 'b': 1, 'count': 24},
                    {'a': 4, 'b': 2, 'count': 48},
                    {'a': 5, 'b': 1, 'count': 30}
                ],
                'kinds': ['axial_even', 'axial_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'1,0,0;0,1,0': Rational(1,1)},
                            {'1,0,0;0,0,1': Rational(1,1)},
                            {'0,1,0;1,0,0': Rational(1,1)},
                            {'0,0,1;1,0,0': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'1,0,0;2,0,0': Rational(1,1)},
                            {'1,0,0;0,2,0': Rational(1,1)},
                            {'1,0,0;0,1,1': Rational(1,1)},
                            {'1,0,0;0,0,2': Rational(1,1)},
                            {'0,1,0;1,1,0': Rational(1,1)},
                            {'0,1,0;1,0,1': Rational(1,1)},
                            {'0,0,1;1,1,0': Rational(1,1)},
                            {'0,0,1;1,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'1,0,0;2,1,0': Rational(1,1)},
                            {'1,0,0;2,0,1': Rational(1,1)},
                            {'1,0,0;0,3,0': Rational(1,1)},
                            {'1,0,0;0,2,1': Rational(1,1)},
                            {'1,0,0;0,1,2': Rational(1,1)},
                            {'1,0,0;0,0,3': Rational(1,1)},
                            {'0,1,0;3,0,0': Rational(1,1)},
                            {'0,1,0;1,2,0': Rational(1,1)},
                            {'0,1,0;1,1,1': Rational(1,1)},
                            {'0,1,0;1,0,2': Rational(1,1)},
                            {'0,0,1;3,0,0': Rational(1,1)},
                            {'0,0,1;1,2,0': Rational(1,1)},
                            {'0,0,1;1,1,1': Rational(1,1)},
                            {'0,0,1;1,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'2,0,0;0,1,0': Rational(1,1)},
                            {'2,0,0;0,0,1': Rational(1,1)},
                            {'1,1,0;1,0,0': Rational(1,1)},
                            {'1,0,1;1,0,0': Rational(1,1)},
                            {'0,2,0;0,1,0': Rational(1,1)},
                            {'0,2,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1)},
                            {'0,1,1;0,0,1': Rational(1,1)},
                            {'0,0,2;0,1,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    'rotation/D1d#/invariants/vector_pairs/2/polynomials/4',
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'3,0,0;0,1,0': Rational(1,1)},
                            {'3,0,0;0,0,1': Rational(1,1)},
                            {'2,1,0;1,0,0': Rational(1,1)},
                            {'2,0,1;1,0,0': Rational(1,1)},
                            {'1,2,0;0,1,0': Rational(1,1)},
                            {'1,2,0;0,0,1': Rational(1,1)},
                            {'1,1,1;0,1,0': Rational(1,1)},
                            {'1,1,1;0,0,1': Rational(1,1)},
                            {'1,0,2;0,1,0': Rational(1,1)},
                            {'1,0,2;0,0,1': Rational(1,1)},
                            {'0,3,0;1,0,0': Rational(1,1)},
                            {'0,2,1;1,0,0': Rational(1,1)},
                            {'0,1,2;1,0,0': Rational(1,1)},
                            {'0,0,3;1,0,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': 'rotation/C1v#/invariants/vector_pairs/0/counts',
                'kinds': ['axial_odd', 'axial_odd'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'1,0,0;1,0,0': Rational(1,1)},
                            {'0,1,0;0,1,0': Rational(1,1)},
                            {'0,1,0;0,0,1': Rational(1,1)},
                            {'0,0,1;0,1,0': Rational(1,1)},
                            {'0,0,1;0,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'1,0,0;1,1,0': Rational(1,1)},
                            {'1,0,0;1,0,1': Rational(1,1)},
                            {'0,1,0;2,0,0': Rational(1,1)},
                            {'0,1,0;0,2,0': Rational(1,1)},
                            {'0,1,0;0,1,1': Rational(1,1)},
                            {'0,1,0;0,0,2': Rational(1,1)},
                            {'0,0,1;2,0,0': Rational(1,1)},
                            {'0,0,1;0,2,0': Rational(1,1)},
                            {'0,0,1;0,1,1': Rational(1,1)},
                            {'0,0,1;0,0,2': Rational(1,1)}
                        ]
                    },
                    'rotation/D1d#/invariants/vector_pairs/2/polynomials/2',
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'2,0,0;0,1,0': Rational(1,1)},
                            {'2,0,0;0,0,1': Rational(1,1)},
                            {'1,1,0;1,0,0': Rational(1,1)},
                            {'1,0,1;1,0,0': Rational(1,1)},
                            {'0,2,0;0,1,0': Rational(1,1)},
                            {'0,2,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1)},
                            {'0,1,1;0,0,1': Rational(1,1)},
                            {'0,0,2;0,1,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    'rotation/D1d#/invariants/vector_pairs/2/polynomials/4',
                    'rotation/D1d#/invariants/vector_pairs/2/polynomials/5'
                ]
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D1d-S2.json.gz',
        'levels': [
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Ag',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 5]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 2, 0, 4, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 2, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 2]}
                }
            },
            {
                'case': 'a',
                'dimension': 1,
                'kramers': False,
                'level': 'Au',
                'operators': {'terms': [{'irrep': 'Ag', 'multiplicity': 1}]},
                'properties': {
                    'first_rank_splitting': {},
                    'g_matrix_rank': 1,
                    'operator_span': 1,
                    'splits_first_order': {}
                },
                'rows': {
                    'electric': {'count': [1, 0, 3, 0, 5]},
                    'electric-toroidal': {'count': [0, 1, 0, 3, 0]},
                    'magnetic': {'count': [0, 2, 0, 4, 0]},
                    'magnetic-toroidal': {'count': [0, 0, 2, 0, 4]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [1, 0, 1]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 1, 0, 1]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 2]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [0, 0, 2]}
                }
            },
            {
                'dimension': 3,
                'kramers': False,
                'level': 'D(1)',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 6}, {'irrep': 'Bg', 'multiplicity': 3}]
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
                    'electric': {'count': [6, 0, 24, 0, 42]},
                    'electric-toroidal': {'count': [0, 12, 0, 30, 0]},
                    'magnetic': {'count': [0, 15, 0, 33, 0]},
                    'magnetic-toroidal': {'count': [3, 0, 21, 0, 39]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [6, 0, 12]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 12, 0, 6]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 15, 0, 3]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [3, 0, 15]}
                }
            },
            {
                'dimension': 5,
                'kramers': False,
                'level': 'D(2)',
                'operators': {
                    'terms': [{'irrep': 'Ag', 'multiplicity': 15}, {'irrep': 'Bg', 'multiplicity': 10}]
                },
                'properties': {
                    'first_rank_splitting': {'even': 0, 'odd': 0},
                    'g_matrix_rank': 3,
                    'operator_span': 25,
                    'splits_first_order': {
                        'electric': [0, 2],
                        'electric-toroidal': [1],
                        'magnetic': [1],
                        'magnetic-toroidal': [0, 2]
                    }
                },
                'rows': {
                    'electric': {'count': [15, 0, 65, 0, 115]},
                    'electric-toroidal': {'count': [0, 35, 0, 85, 0]},
                    'magnetic': {'count': [0, 40, 0, 90, 0]},
                    'magnetic-toroidal': {'count': [10, 0, 60, 0, 110]}
                },
                'series': {
                    'electric': {'denominator': [2, 2], 'numerator': [15, 0, 35]},
                    'electric-toroidal': {'denominator': [2, 2], 'numerator': [0, 35, 0, 15]},
                    'magnetic': {'denominator': [2, 2], 'numerator': [0, 40, 0, 10]},
                    'magnetic-toroidal': {'denominator': [2, 2], 'numerator': [10, 0, 40]}
                }
            }
        ]
    },
    'level_operators': [],
    'orbifold': {
        'G': 'rotation/D1d#/orbifold',
        'H': 'rotation/S2#/orbifold',
        'images': {
            'axial_even': 'rotation/C2#/orbifold',
            'axial_odd': 'rotation/C1v#/orbifold',
            'polar_even': 'rotation/C2h#/orbifold',
            'polar_odd': 'rotation/C2h#/orbifold'
        }
    },
    'permutation_representations': 'rotation/D1d#/permutation_representations',
    'representative': 1,
    'schema': 'point-group-atlas/magnetic/group/1',
    'signs': [
        {'class': 'E', 'elements': [0], 'sign': 1},
        {'class': 'C2', 'elements': [1], 'sign': -1},
        {'class': 'i', 'elements': [2], 'sign': 1},
        {'class': 'sd', 'elements': [3], 'sign': -1}
    ],
    'splitting': [
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Ag',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'Ag',
            'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Ag',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'Bg',
            'terms': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Au',
                    'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}]
                }
            ],
            'irrep': 'Au',
            'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
        },
        {
            'blocks': [
                {
                    'N': Rational(1,1),
                    'copy': 1,
                    'corepresentation': 'Au',
                    'partners': [
                        {'mu': 1, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1}]}
                    ]
                }
            ],
            'irrep': 'Bu',
            'terms': [{'corepresentation': 'Au', 'multiplicity': 1}]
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(-1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 1,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 1},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 1,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 2},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 1},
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
                    'J': 2,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(-1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 2},
                    'kappa': 2,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(-1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 1},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 2},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 3},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 4},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 1},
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
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 2},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 3},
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
                    'J': 4,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 4},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(-1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 2},
                    'kappa': 2,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(-1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 4},
                    'kappa': 4,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(-1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 1},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 2},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 3},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 4},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 5},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 6},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 6},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 7},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 1},
                    'kappa': 8,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 2},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 3},
                    'kappa': 10,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 4},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 5},
                    'kappa': 12,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 6},
                    'kappa': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(-1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 2},
                    'kappa': 2,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(-1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 4},
                    'kappa': 4,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(-1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 6},
                    'kappa': 6,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 7},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(-1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 1},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 2},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 3},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 4},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 5},
                    'kappa': 12,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 6},
                    'kappa': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 7},
                    'kappa': 14,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 8},
                    'kappa': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 6},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 7},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 8},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'m': 7, 'q': [1, 1]}, {'m': -7, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 9},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 1},
                    'kappa': 10,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 2},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 3},
                    'kappa': 12,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 4},
                    'kappa': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 5},
                    'kappa': 14,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 6},
                    'kappa': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 7},
                    'kappa': 16,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 8},
                    'kappa': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(-1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(-1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 2},
                    'kappa': 2,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(-1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 4},
                    'kappa': 4,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(-1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 6},
                    'kappa': 6,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 7},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(-1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 8},
                    'kappa': 8,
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
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Au', 'kappa': 9},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 9}, {'e': Rational(-1,1), 'm': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 1},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 0}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 2},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 1}, {'e': Rational(1,1), 'm': -1}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 3},
                    'kappa': 12,
                    'vectors': [
                        {
                            'components': [{'m': 2, 'q': [1, 1]}, {'m': -2, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 4},
                    'kappa': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 3}, {'e': Rational(1,1), 'm': -3}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 5},
                    'kappa': 14,
                    'vectors': [
                        {
                            'components': [{'m': 4, 'q': [1, 1]}, {'m': -4, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 6},
                    'kappa': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 5}, {'e': Rational(1,1), 'm': -5}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 7},
                    'kappa': 16,
                    'vectors': [
                        {
                            'components': [{'m': 6, 'q': [1, 1]}, {'m': -6, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 8},
                    'kappa': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 9},
                    'kappa': 18,
                    'vectors': [
                        {
                            'components': [{'m': 8, 'q': [1, 1]}, {'m': -8, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'corepresentation': 'Au',
                    'dim': 1,
                    'from': {'irrep': 'Bu', 'kappa': 10},
                    'kappa': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 9}, {'e': Rational(1,1), 'm': -9}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 1},
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 2},
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [{'m': 1, 'q': [1, 1]}, {'m': -1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 3},
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 4},
                    'kappa': 4,
                    'vectors': [
                        {
                            'components': [{'m': 3, 'q': [1, 1]}, {'m': -3, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 5},
                    'kappa': 5,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 6},
                    'kappa': 6,
                    'vectors': [
                        {
                            'components': [{'m': 5, 'q': [1, 1]}, {'m': -5, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 7},
                    'kappa': 7,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 8},
                    'kappa': 8,
                    'vectors': [
                        {
                            'components': [{'m': 7, 'q': [1, 1]}, {'m': -7, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 9},
                    'kappa': 9,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 10},
                    'kappa': 10,
                    'vectors': [
                        {
                            'components': [{'m': 9, 'q': [1, 1]}, {'m': -9, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Ag', 'kappa': 11},
                    'kappa': 11,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 10}, {'e': Rational(1,1), 'm': -10}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 1},
                    'kappa': 12,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 2},
                    'kappa': 13,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(-1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 3},
                    'kappa': 14,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 4},
                    'kappa': 15,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(-1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 5},
                    'kappa': 16,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 6},
                    'kappa': 17,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(-1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 7},
                    'kappa': 18,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 8},
                    'kappa': 19,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(-1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 9},
                    'kappa': 20,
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
                    'corepresentation': 'Ag',
                    'dim': 1,
                    'from': {'irrep': 'Bg', 'kappa': 10},
                    'kappa': 21,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 10}, {'e': Rational(-1,1), 'm': -10}],
                            'mu': 1
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'from': 'rotation/D1d#/subduction_basis',
        'status': 'split'
    },
    'subduction_corepresentations': {
        'J_max': 6,
        'g': [
            {'Ag': 1, 'Au': 0},
            {'Ag': 3, 'Au': 0},
            {'Ag': 5, 'Au': 0},
            {'Ag': 7, 'Au': 0},
            {'Ag': 9, 'Au': 0},
            {'Ag': 11, 'Au': 0},
            {'Ag': 13, 'Au': 0}
        ],
        'u': [
            {'Ag': 0, 'Au': 1},
            {'Ag': 0, 'Au': 3},
            {'Ag': 0, 'Au': 5},
            {'Ag': 0, 'Au': 7},
            {'Ag': 0, 'Au': 9},
            {'Ag': 0, 'Au': 11},
            {'Ag': 0, 'Au': 13}
        ]
    },
    'subduction_o3': 'rotation/S2#/subduction_o3',
    'subgroup_lattice': {
        'lattice': 'rotation/D1d#/subgroup_lattice',
        'nodes': [
            {'magnetic_type': 'I', 'node': 'n00', 'record': 'rotation/C1#', 'symbol': 'C_1'},
            {
                'magnetic_type': 'III',
                'node': 'n01',
                'record': 'magnetic/C2-C1#',
                'symbol': 'C_2(C_1)',
                'unitary': {'member': 0, 'node': 'n00'}
            },
            {'magnetic_type': 'I', 'node': 'n02', 'record': 'rotation/S2#', 'symbol': 'S_2'},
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
                'record': 'magnetic/C2h-S2#',
                'symbol': 'C_2h(S_2)',
                'unitary': {'member': 0, 'node': 'n02'}
            }
        ]
    },
    'symmetrized_powers': [
        {
            'antisymmetrized_square': [],
            'corepresentation': 'Ag',
            'symmetrized_cube': [{'corepresentation': 'Ag', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        },
        {
            'antisymmetrized_square': [],
            'corepresentation': 'Au',
            'symmetrized_cube': [{'corepresentation': 'Au', 'multiplicity': 1}],
            'symmetrized_square': [{'corepresentation': 'Ag', 'multiplicity': 1}]
        }
    ],
    'unitary_irreps': 'rotation/S2#/character_table/irreps',
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 10, '1,3': 0, '2,1': 0, '2,2': 20, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 10, '1,3': 16, '2,1': 10, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 10, '2,2': 20, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 14, '2,1': 0, '2,2': 20, '3,1': 14},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Ag',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 10, '1,3': 0, '2,1': 0, '2,2': 20, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 5, '1,2': 10, '1,3': 16, '2,1': 10, '2,2': 20, '3,1': 16},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 10, '2,2': 20, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 4, '1,2': 0, '1,3': 14, '2,1': 0, '2,2': 20, '3,1': 14},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'Au',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [1, 0, 1]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [1]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 84, '1,3': 0, '2,1': 0, '2,2': 168, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 42, '1,2': 84, '1,3': 138, '2,1': 84, '2,2': 168, '3,1': 138},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 84, '2,2': 168, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 39, '1,2': 0, '1,3': 132, '2,1': 0, '2,2': 168, '3,1': 132},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [6, 6, 6]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [6, 3]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [6, 0, 12]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [6, 0, 12]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 0, '1,2': 230, '1,3': 0, '2,1': 0, '2,2': 460, '3,1': 0},
                    'vectors': ['axial_odd', 'polar_even']
                },
                {
                    'counts': {'1,1': 115, '1,2': 230, '1,3': 380, '2,1': 230, '2,2': 460, '3,1': 380},
                    'vectors': ['axial_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 230, '2,2': 460, '3,1': 0},
                    'vectors': ['polar_odd', 'axial_odd']
                },
                {
                    'counts': {'1,1': 110, '1,2': 0, '1,3': 370, '2,1': 0, '2,2': 460, '3,1': 370},
                    'vectors': ['polar_even', 'polar_odd']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial_even': {'denominator': [1, 2, 2], 'numerator': [15, 20, 15]},
                'axial_odd': {'denominator': [1, 1, 2], 'numerator': [15, 10]},
                'polar_even': {'denominator': [2, 2, 2], 'numerator': [15, 0, 35]},
                'polar_odd': {'denominator': [2, 2, 2], 'numerator': [15, 0, 35]}
            }
        }
    ]
}
