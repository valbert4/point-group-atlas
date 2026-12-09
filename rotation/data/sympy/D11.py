# D11 (D_11): data/json/D11.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3t = {
    'cartesian_tensors': {
        'functions': [
            {
                'J': 0,
                'irreps': ['A1'],
                'kind': 'polar',
                'name': 's',
                'poly': {'0,0,0': Rational(1,1)},
                'set': 's',
                'single_irrep': True,
                'space': 'polar-0'
            },
            {
                'J': 1,
                'irreps': ['E1'],
                'kind': 'polar',
                'name': 'p_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['E1'],
                'kind': 'polar',
                'name': 'p_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['A2'],
                'kind': 'polar',
                'name': 'p_z',
                'poly': {'0,0,1': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 2,
                'irreps': ['A1'],
                'kind': 'polar',
                'name': 'd_z2',
                'poly': {'0,0,2': Rational(2,1), '0,2,0': Rational(-1,1), '2,0,0': Rational(-1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['E2'],
                'kind': 'polar',
                'name': 'd_x2-y2',
                'poly': {'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['E2'],
                'kind': 'polar',
                'name': 'd_xy',
                'poly': {'1,1,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['E1'],
                'kind': 'polar',
                'name': 'd_yz',
                'poly': {'0,1,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['E1'],
                'kind': 'polar',
                'name': 'd_zx',
                'poly': {'1,0,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 3,
                'irreps': ['A2'],
                'kind': 'polar',
                'name': 'f_z3',
                'poly': {'0,0,3': Rational(2,1), '0,2,1': Rational(-3,1), '2,0,1': Rational(-3,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E1'],
                'kind': 'polar',
                'name': 'f_xz2',
                'poly': {'1,0,2': Rational(4,1), '1,2,0': Rational(-1,1), '3,0,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E1'],
                'kind': 'polar',
                'name': 'f_yz2',
                'poly': {'0,1,2': Rational(4,1), '0,3,0': Rational(-1,1), '2,1,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E2'],
                'kind': 'polar',
                'name': 'f_z(x2-y2)',
                'poly': {'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E2'],
                'kind': 'polar',
                'name': 'f_xyz',
                'poly': {'1,1,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E3'],
                'kind': 'polar',
                'name': 'f_x(x2-3y2)',
                'poly': {'1,2,0': Rational(-3,1), '3,0,0': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E3'],
                'kind': 'polar',
                'name': 'f_y(3x2-y2)',
                'poly': {'0,3,0': Rational(-1,1), '2,1,0': Rational(3,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 1,
                'irreps': ['E1'],
                'kind': 'axial',
                'name': 'R_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': True,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['E1'],
                'kind': 'axial',
                'name': 'R_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': True,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['A2'],
                'kind': 'axial',
                'name': 'R_z',
                'poly': {'0,0,1': Rational(1,1)},
                'set': 'axial',
                'single_irrep': True,
                'space': 'axial-1'
            }
        ],
        'spaces': [
            {
                'blocks': [
                    {
                        'basis': [{'0,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 1
                    }
                ],
                'dim': 1,
                'harmonic_dim': 1,
                'id': 'polar-0',
                'kind': 'polar',
                'multiplicities': {'A1': 1},
                'rank': 0
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'1,0,0': Rational(1,1)}, {'0,1,0': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'polar-1',
                'kind': 'polar',
                'multiplicities': {'A2': 1, 'E1': 1},
                'rank': 1
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,0': Rational(1,1), '2,0,0': Rational(1,1)}, {'0,0,2': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'1,0,1': Rational(1,1)}, {'0,1,1': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)}, {'1,1,0': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E2',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'polar-2',
                'kind': 'polar',
                'multiplicities': {'A1': 2, 'E1': 1, 'E2': 1},
                'rank': 2
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,1': Rational(1,1), '2,0,1': Rational(1,1)}, {'0,0,3': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'1,2,0': Rational(1,1), '3,0,0': Rational(1,1)},
                            {'0,3,0': Rational(1,1), '2,1,0': Rational(1,1)},
                            {'1,0,2': Rational(1,1)},
                            {'0,1,2': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)}, {'1,1,1': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'1,2,0': Rational(-3,1), '3,0,0': Rational(1,1)},
                            {'0,3,0': Rational(-1,1), '2,1,0': Rational(3,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E3',
                        'multiplicity': 1
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'polar-3',
                'kind': 'polar',
                'multiplicities': {'A2': 2, 'E1': 2, 'E2': 1, 'E3': 1},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'0,4,0': Rational(1,1), '2,2,0': Rational(2,1), '4,0,0': Rational(1,1)},
                            {'0,2,2': Rational(1,1), '2,0,2': Rational(1,1)},
                            {'0,0,4': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'1,2,1': Rational(1,1), '3,0,1': Rational(1,1)},
                            {'0,3,1': Rational(1,1), '2,1,1': Rational(1,1)},
                            {'1,0,3': Rational(1,1)},
                            {'0,1,3': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'0,4,0': Rational(-1,1), '4,0,0': Rational(1,1)},
                            {'1,3,0': Rational(1,1), '3,1,0': Rational(1,1)},
                            {'0,2,2': Rational(-1,1), '2,0,2': Rational(1,1)},
                            {'1,1,2': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'E2',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'1,2,1': Rational(-3,1), '3,0,1': Rational(1,1)},
                            {'0,3,1': Rational(-1,1), '2,1,1': Rational(3,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E3',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'0,4,0': Rational(1,1), '2,2,0': Rational(-6,1), '4,0,0': Rational(1,1)},
                            {'1,3,0': Rational(-1,1), '3,1,0': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E4',
                        'multiplicity': 1
                    }
                ],
                'dim': 15,
                'harmonic_dim': 9,
                'id': 'polar-4',
                'kind': 'polar',
                'multiplicities': {'A1': 3, 'E1': 2, 'E2': 2, 'E3': 1, 'E4': 1},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'1,0,0': Rational(1,1)}, {'0,1,0': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'axial-1',
                'kind': 'axial',
                'multiplicities': {'A2': 1, 'E1': 1},
                'rank': 1
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,0': Rational(1,1), '2,0,0': Rational(1,1)}, {'0,0,2': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'1,0,1': Rational(1,1)}, {'0,1,1': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)}, {'1,1,0': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E2',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'axial-2',
                'kind': 'axial',
                'multiplicities': {'A1': 2, 'E1': 1, 'E2': 1},
                'rank': 2
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,1': Rational(1,1), '2,0,1': Rational(1,1)}, {'0,0,3': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'1,2,0': Rational(1,1), '3,0,0': Rational(1,1)},
                            {'0,3,0': Rational(1,1), '2,1,0': Rational(1,1)},
                            {'1,0,2': Rational(1,1)},
                            {'0,1,2': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)}, {'1,1,1': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'1,2,0': Rational(-3,1), '3,0,0': Rational(1,1)},
                            {'0,3,0': Rational(-1,1), '2,1,0': Rational(3,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E3',
                        'multiplicity': 1
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'axial-3',
                'kind': 'axial',
                'multiplicities': {'A2': 2, 'E1': 2, 'E2': 1, 'E3': 1},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'11': Rational(2,1), '22': Rational(2,1), '66': Rational(1,1)},
                            {'12': Rational(2,1), '66': Rational(-1,1)},
                            {'13': Rational(1,1), '23': Rational(1,1)},
                            {'33': Rational(1,1)},
                            {'44': Rational(1,1), '55': Rational(1,1)}
                        ],
                        'dim': 5,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 5
                    },
                    {
                        'basis': [
                            {'14': Rational(2,1), '56': Rational(-1,1)},
                            {'15': Rational(2,1), '46': Rational(1,1)},
                            {'24': Rational(2,1), '56': Rational(1,1)},
                            {'25': Rational(2,1), '46': Rational(-1,1)},
                            {'34': Rational(1,1)},
                            {'35': Rational(1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '22': Rational(-1,1)},
                            {'13': Rational(1,1), '23': Rational(-1,1)},
                            {'16': Rational(1,1), '26': Rational(1,1)},
                            {'36': Rational(1,1)},
                            {'44': Rational(1,1), '55': Rational(-1,1)},
                            {'45': Rational(1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'E2',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1), '24': Rational(-1,1), '56': Rational(1,1)},
                            {'15': Rational(1,1), '25': Rational(-1,1), '46': Rational(-1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E3',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '12': Rational(-1,1),
                                '22': Rational(1,1),
                                '66': Rational(-1,1)
                            },
                            {'16': Rational(1,1), '26': Rational(-1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E4',
                        'multiplicity': 1
                    }
                ],
                'dim': 21,
                'id': 'elastic',
                'kind': 'polar',
                'multiplicities': {'A1': 5, 'E1': 3, 'E2': 3, 'E3': 1, 'E4': 1},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [{'14': Rational(1,1), '25': Rational(-1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'15': Rational(1,1), '24': Rational(1,1)},
                            {'31': Rational(1,1), '32': Rational(1,1)},
                            {'33': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '26': Rational(1,1)},
                            {'12': Rational(1,1), '26': Rational(-1,1)},
                            {'13': Rational(1,1)},
                            {'16': Rational(1,1), '22': Rational(1,1)},
                            {'21': Rational(1,1), '22': Rational(1,1)},
                            {'23': Rational(1,1)},
                            {'34': Rational(1,1)},
                            {'35': Rational(1,1)}
                        ],
                        'dim': 8,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1), '25': Rational(1,1)},
                            {'15': Rational(1,1), '24': Rational(-1,1)},
                            {'31': Rational(1,1), '32': Rational(-1,1)},
                            {'36': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'E2',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '12': Rational(-1,1), '26': Rational(-2,1)},
                            {'16': Rational(2,1), '21': Rational(1,1), '22': Rational(-1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E3',
                        'multiplicity': 1
                    }
                ],
                'dim': 18,
                'id': 'piezoelectric',
                'kind': 'polar',
                'multiplicities': {'A1': 1, 'A2': 3, 'E1': 4, 'E2': 2, 'E3': 1},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [{'41': Rational(1,1), '52': Rational(-1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'13': Rational(1,1), '23': Rational(1,1)},
                            {'33': Rational(1,1)},
                            {'42': Rational(1,1), '51': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '62': Rational(1,1)},
                            {'12': Rational(1,1), '61': Rational(-1,1)},
                            {'21': Rational(1,1), '62': Rational(-1,1)},
                            {'22': Rational(1,1), '61': Rational(1,1)},
                            {'31': Rational(1,1)},
                            {'32': Rational(1,1)},
                            {'43': Rational(1,1)},
                            {'53': Rational(1,1)}
                        ],
                        'dim': 8,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {'13': Rational(1,1), '23': Rational(-1,1)},
                            {'41': Rational(1,1), '52': Rational(1,1)},
                            {'42': Rational(1,1), '51': Rational(-1,1)},
                            {'63': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'E2',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '21': Rational(-1,1), '62': Rational(-2,1)},
                            {'12': Rational(1,1), '22': Rational(-1,1), '61': Rational(2,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E3',
                        'multiplicity': 1
                    }
                ],
                'dim': 18,
                'id': 'electrogyration',
                'kind': 'axial',
                'multiplicities': {'A1': 1, 'A2': 3, 'E1': 4, 'E2': 2, 'E3': 1},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'11': Rational(2,1), '22': Rational(2,1), '66': Rational(1,1)},
                            {'12': Rational(2,1), '21': Rational(2,1), '66': Rational(-1,1)},
                            {'13': Rational(1,1), '23': Rational(1,1)},
                            {'31': Rational(1,1), '32': Rational(1,1)},
                            {'33': Rational(1,1)},
                            {'44': Rational(1,1), '55': Rational(1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 6
                    },
                    {
                        'basis': [
                            {
                                '16': Rational(1,1),
                                '26': Rational(-1,1),
                                '61': Rational(-1,1),
                                '62': Rational(1,1)
                            },
                            {'45': Rational(1,1), '54': Rational(-1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'14': Rational(2,1), '65': Rational(-1,1)},
                            {'15': Rational(2,1), '64': Rational(1,1)},
                            {'24': Rational(2,1), '65': Rational(1,1)},
                            {'25': Rational(2,1), '64': Rational(-1,1)},
                            {'34': Rational(1,1)},
                            {'35': Rational(1,1)},
                            {'41': Rational(2,1), '56': Rational(-1,1)},
                            {'42': Rational(2,1), '56': Rational(1,1)},
                            {'43': Rational(1,1)},
                            {'46': Rational(1,1), '52': Rational(-2,1)},
                            {'51': Rational(1,1), '52': Rational(1,1)},
                            {'53': Rational(1,1)}
                        ],
                        'dim': 12,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 6
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '22': Rational(-1,1)},
                            {'12': Rational(1,1), '21': Rational(-1,1)},
                            {'13': Rational(1,1), '23': Rational(-1,1)},
                            {'16': Rational(1,1), '26': Rational(1,1)},
                            {'31': Rational(1,1), '32': Rational(-1,1)},
                            {'36': Rational(1,1)},
                            {'44': Rational(1,1), '55': Rational(-1,1)},
                            {'45': Rational(1,1), '54': Rational(1,1)},
                            {'61': Rational(1,1), '62': Rational(1,1)},
                            {'63': Rational(1,1)}
                        ],
                        'dim': 10,
                        'field': 'Q',
                        'irrep': 'E2',
                        'multiplicity': 5
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1), '24': Rational(-1,1), '65': Rational(1,1)},
                            {'15': Rational(1,1), '25': Rational(-1,1), '64': Rational(-1,1)},
                            {'41': Rational(1,1), '42': Rational(-1,1), '56': Rational(1,1)},
                            {'46': Rational(1,1), '51': Rational(-1,1), '52': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'E3',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '12': Rational(-1,1),
                                '21': Rational(-1,1),
                                '22': Rational(1,1),
                                '66': Rational(-1,1)
                            },
                            {
                                '16': Rational(1,1),
                                '26': Rational(-1,1),
                                '61': Rational(1,1),
                                '62': Rational(-1,1)
                            }
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E4',
                        'multiplicity': 1
                    }
                ],
                'dim': 36,
                'id': 'photoelastic',
                'kind': 'polar',
                'multiplicities': {'A1': 6, 'A2': 2, 'E1': 6, 'E2': 5, 'E3': 2, 'E4': 1},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {
                                '1111': Rational(3,1),
                                '1122': Rational(1,1),
                                '2112': Rational(1,1),
                                '2222': Rational(3,1)
                            },
                            {'1133': Rational(1,1), '2233': Rational(1,1)},
                            {'3113': Rational(1,1), '3223': Rational(1,1)},
                            {'3333': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {
                                '1112': Rational(1,1),
                                '1222': Rational(3,1),
                                '2111': Rational(-3,1),
                                '2122': Rational(-1,1)
                            },
                            {'1233': Rational(1,1), '2133': Rational(-1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'1113': Rational(2,1), '2123': Rational(1,1)},
                            {'1123': Rational(1,1), '2223': Rational(2,1)},
                            {'1223': Rational(2,1), '2123': Rational(-1,1)},
                            {'1333': Rational(1,1)},
                            {'2113': Rational(1,1), '2223': Rational(1,1)},
                            {'2333': Rational(1,1)},
                            {'3111': Rational(3,1), '3122': Rational(1,1)},
                            {'3112': Rational(1,1), '3222': Rational(3,1)},
                            {'3133': Rational(1,1)},
                            {'3233': Rational(1,1)}
                        ],
                        'dim': 10,
                        'field': 'Q',
                        'irrep': 'E1',
                        'multiplicity': 5
                    },
                    {
                        'basis': [
                            {'1111': Rational(1,1), '2222': Rational(-1,1)},
                            {'1112': Rational(1,1), '2122': Rational(1,1)},
                            {'1122': Rational(1,1), '2112': Rational(-1,1)},
                            {'1133': Rational(1,1), '2233': Rational(-1,1)},
                            {'1222': Rational(1,1), '2111': Rational(1,1)},
                            {'1233': Rational(1,1), '2133': Rational(1,1)},
                            {'3113': Rational(1,1), '3223': Rational(-1,1)},
                            {'3123': Rational(1,1)}
                        ],
                        'dim': 8,
                        'field': 'Q',
                        'irrep': 'E2',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {'1113': Rational(1,1), '1223': Rational(-1,1), '2123': Rational(-1,1)},
                            {'1123': Rational(1,1), '2113': Rational(1,1), '2223': Rational(-1,1)},
                            {'3111': Rational(1,1), '3122': Rational(-1,1)},
                            {'3112': Rational(1,1), '3222': Rational(-1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'E3',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '1111': Rational(1,1),
                                '1122': Rational(-1,1),
                                '2112': Rational(-1,1),
                                '2222': Rational(1,1)
                            },
                            {
                                '1112': Rational(1,1),
                                '1222': Rational(-1,1),
                                '2111': Rational(1,1),
                                '2122': Rational(-1,1)
                            }
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E4',
                        'multiplicity': 1
                    }
                ],
                'dim': 30,
                'id': 'third-harmonic',
                'kind': 'polar',
                'multiplicities': {'A1': 4, 'A2': 2, 'E1': 5, 'E2': 4, 'E3': 2, 'E4': 1},
                'rank': 4
            },
            {
                'dim': 81,
                'id': 'general-4',
                'kind': 'polar',
                'multiplicities': {'A1': 10, 'A2': 9, 'E1': 16, 'E2': 10, 'E3': 4, 'E4': 1},
                'rank': 4
            }
        ]
    },
    'character_table': {
        'class_count': 7,
        'classes': [
            {
                'ambivalent': True,
                'angle': [0, 1],
                'axis_order_n': 1,
                'axis_type': 'identity',
                'centralizer_order': 22,
                'det': 1,
                'display': 'E',
                'element_order': 1,
                'id': 'E',
                'inverse_class': 'E',
                'label': 'E',
                'pole': {'kind': 'none'},
                'power_map': 'E',
                'power_maps': {'11': 'E', '2': 'E'},
                'size': 1
            },
            {
                'ambivalent': True,
                'angle': [1, 11],
                'axis_order_n': 11,
                'axis_type': 'principal',
                'centralizer_order': 11,
                'det': 1,
                'display': '2C_{11}',
                'element_order': 11,
                'id': 'C11',
                'inverse_class': 'C11',
                'label': '2C_11',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C112',
                'power_maps': {'11': 'E', '2': 'C112'},
                'size': 2
            },
            {
                'ambivalent': True,
                'angle': [2, 11],
                'axis_order_n': 11,
                'axis_type': 'principal',
                'centralizer_order': 11,
                'det': 1,
                'display': '2C_{11}^{2}',
                'element_order': 11,
                'id': 'C112',
                'inverse_class': 'C112',
                'label': '2C_11^2',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C114',
                'power_maps': {'11': 'E', '2': 'C114'},
                'size': 2
            },
            {
                'ambivalent': True,
                'angle': [3, 11],
                'axis_order_n': 11,
                'axis_type': 'principal',
                'centralizer_order': 11,
                'det': 1,
                'display': '2C_{11}^{3}',
                'element_order': 11,
                'id': 'C113',
                'inverse_class': 'C113',
                'label': '2C_11^3',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C115',
                'power_maps': {'11': 'E', '2': 'C115'},
                'size': 2
            },
            {
                'ambivalent': True,
                'angle': [4, 11],
                'axis_order_n': 11,
                'axis_type': 'principal',
                'centralizer_order': 11,
                'det': 1,
                'display': '2C_{11}^{4}',
                'element_order': 11,
                'id': 'C114',
                'inverse_class': 'C114',
                'label': '2C_11^4',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C113',
                'power_maps': {'11': 'E', '2': 'C113'},
                'size': 2
            },
            {
                'ambivalent': True,
                'angle': [5, 11],
                'axis_order_n': 11,
                'axis_type': 'principal',
                'centralizer_order': 11,
                'det': 1,
                'display': '2C_{11}^{5}',
                'element_order': 11,
                'id': 'C115',
                'inverse_class': 'C115',
                'label': '2C_11^5',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C11',
                'power_maps': {'11': 'E', '2': 'C11'},
                'size': 2
            },
            {
                'ambivalent': True,
                'angle': [1, 2],
                'axis_order_n': 2,
                'axis_type': 'perpendicular',
                'centralizer_order': 2,
                'det': 1,
                'display': '11C_{2}',
                'element_order': 2,
                'id': 'C2',
                'inverse_class': 'C2',
                'label': '11C_2',
                'pole': {'azimuth_turn': [0, 1], 'kind': 'axis'},
                'power_map': 'E',
                'power_maps': {'11': 'C2', '2': 'E'},
                'size': 11
            }
        ],
        'irreps': [
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(1,1)
                ],
                'conjugate_of': None,
                'dim': 1,
                'display': 'A_{1}',
                'frobenius_schur': 1,
                'id': 'A1',
                'image': 'C_1',
                'kernel': 'n03',
                'label': 'A_1',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': 'A_1',
                'pair_label': None
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(1,1),
                    Rational(-1,1)
                ],
                'conjugate_of': None,
                'dim': 1,
                'display': 'A_{2}',
                'frobenius_schur': 1,
                'id': 'A2',
                'image': 'C_2',
                'kernel': 'n02',
                'label': 'A_2',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': 'A_2',
                'pair_label': None
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{1}',
                'frobenius_schur': 1,
                'id': 'E1',
                'image': 'C_11v',
                'kernel': 'n00',
                'label': 'E_1',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,11))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(8,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(8,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(7,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(6,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(6,11)))]
                        ],
                        [[Rational(0,1), Rational(1,1)], [Rational(1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,11)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(8,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(7,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(6,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(6,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(8,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,11))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,11))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'basis': '{(x-iy)^k z^a, (x+iy)^k z^a}',
                        'harmonic_k': 1,
                        'method': 'axial-monomial',
                        'note': 'D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33',
                        'z_parity_exponent': 0
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_1',
                'pair_label': None
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{2}',
                'frobenius_schur': 1,
                'id': 'E2',
                'image': 'C_11v',
                'kernel': 'n00',
                'label': 'E_2',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(7,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(6,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(6,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(8,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(8,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,11))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,11)))]
                        ],
                        [[Rational(0,1), Rational(1,1)], [Rational(1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(7,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(6,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(8,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,11))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,11)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(8,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(6,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,11))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'basis': '{(x-iy)^k z^a, (x+iy)^k z^a}',
                        'harmonic_k': 2,
                        'method': 'axial-monomial',
                        'note': 'D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33',
                        'z_parity_exponent': 0
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_2',
                'pair_label': None
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{3}',
                'frobenius_schur': 1,
                'id': 'E3',
                'image': 'C_11v',
                'kernel': 'n00',
                'label': 'E_3',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(8,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(8,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(6,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(6,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,11)))]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,11))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(7,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,11)))]
                        ],
                        [[Rational(0,1), Rational(1,1)], [Rational(1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(8,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(6,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,11)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(7,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,11))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(6,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(8,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,11))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'basis': '{(x-iy)^k z^a, (x+iy)^k z^a}',
                        'harmonic_k': 3,
                        'method': 'axial-monomial',
                        'note': 'D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33',
                        'z_parity_exponent': 0
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_3',
                'pair_label': None
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{4}',
                'frobenius_schur': 1,
                'id': 'E4',
                'image': 'C_11v',
                'kernel': 'n00',
                'label': 'E_4',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(7,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(8,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(8,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,11)))]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,11))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
                            ]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(6,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(6,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,11)))]
                        ],
                        [[Rational(0,1), Rational(1,1)], [Rational(1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(7,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(8,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,11)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(6,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(6,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,11))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(8,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,11))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'basis': '{(x-iy)^k z^a, (x+iy)^k z^a}',
                        'harmonic_k': 4,
                        'method': 'axial-monomial',
                        'note': 'D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33',
                        'z_parity_exponent': 0
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_4',
                'pair_label': None
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(2,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                    Rational(0,1)
                ],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E_{5}',
                'frobenius_schur': 1,
                'id': 'E5',
                'image': 'C_11v',
                'kernel': 'n00',
                'label': 'E_5',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(6,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(6,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,11))), Rational(0,1)],
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
                            ]
                        ],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                                Rational(0,1)
                            ],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(7,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(8,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,11)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,11))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(8,11)))]
                        ],
                        [[Rational(0,1), Rational(1,1)], [Rational(1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(5,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(6,11))), Rational(0,1)]
                        ],
                        [
                            [
                                Rational(0,1),
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11)))
                            ],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(4,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(7,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(9,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(2,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(3,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(8,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(8,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(3,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(2,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(9,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(7,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(4,11))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,11)))],
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,11)) + Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                                Rational(0,1)
                            ]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(6,11)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(5,11))), Rational(0,1)]
                        ]
                    ],
                    'construction': {
                        'basis': '{(x-iy)^k z^a, (x+iy)^k z^a}',
                        'harmonic_k': 5,
                        'method': 'axial-monomial',
                        'note': 'D = s^a * diag(conj w^k, w^k) when A(g) is a rotation and s^a * [[0, w^k],[conj w^k, 0]] when A(g) is a reflection, w = P11 + i P12, s = P33',
                        'z_parity_exponent': 0
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E_5',
                'pair_label': None
            }
        ]
    },
    'clebsch_gordan': {
        'irreps': ['A1', 'A2', 'E1', 'E2', 'E3', 'E4', 'E5'],
        'kind': 'table',
        'products': [
            {
                'a': 'A1',
                'b': 'A1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'A2',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E2',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E3',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E4',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'A2',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E2',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E3',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E4',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E5',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 2}]}
                        ],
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
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E2',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E3',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E4',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E1',
                'b': 'E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5',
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
                'a': 'E2',
                'b': 'E2',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E4',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E3',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E2',
                'b': 'E4',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5',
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
                'a': 'E2',
                'b': 'E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E3',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E4',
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
                'a': 'E3',
                'b': 'E3',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E5',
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
                'a': 'E3',
                'b': 'E4',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E4',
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
                'a': 'E3',
                'b': 'E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3',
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
                'a': 'E4',
                'b': 'E4',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E3',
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
                'a': 'E4',
                'b': 'E5',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]}
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E2',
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
                'a': 'E5',
                'b': 'E5',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(1,1),
                        'c': 'E1',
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
    'elements': {
        'count': 22,
        'identity_index': 0,
        'items': [
            {
                'angle': [0, 1],
                'class_id': 'E',
                'class_label': 'E',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [0, 1]}},
                'index': 0,
                'inverse': 0,
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 0, 'axis_index': None, 'name': 'E', 'root': 'E', 'sense': None},
                'order': 1,
                'pole': {'kind': 'none'},
                'symbol': 'E'
            },
            {
                'angle': [1, 11],
                'class_id': 'C11',
                'class_label': '2C_11',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [1, 11]}},
                'index': 1,
                'inverse': 2,
                'matrix': [
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44))),
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_11^+', 'root': 'C_11', 'sense': '+'},
                'order': 11,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_11'
            },
            {
                'angle': [10, 11],
                'class_id': 'C11',
                'class_label': '2C_11',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-1, 11]}},
                'index': 2,
                'inverse': 1,
                'matrix': [
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44))),
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_11^-', 'root': 'C_11', 'sense': '-'},
                'order': 11,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_11^10'
            },
            {
                'angle': [2, 11],
                'class_id': 'C112',
                'class_label': '2C_11^2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [2, 11]}},
                'index': 3,
                'inverse': 4,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_11^2+', 'root': 'C_11^2', 'sense': '+'},
                'order': 11,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_11^2'
            },
            {
                'angle': [9, 11],
                'class_id': 'C112',
                'class_label': '2C_11^2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-2, 11]}},
                'index': 4,
                'inverse': 3,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_11^2-', 'root': 'C_11^2', 'sense': '-'},
                'order': 11,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_11^9'
            },
            {
                'angle': [3, 11],
                'class_id': 'C113',
                'class_label': '2C_11^3',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [3, 11]}},
                'index': 5,
                'inverse': 6,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(11,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_11^3+', 'root': 'C_11^3', 'sense': '+'},
                'order': 11,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_11^3'
            },
            {
                'angle': [8, 11],
                'class_id': 'C113',
                'class_label': '2C_11^3',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-3, 11]}},
                'index': 6,
                'inverse': 5,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(11,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_11^3-', 'root': 'C_11^3', 'sense': '-'},
                'order': 11,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_11^8'
            },
            {
                'angle': [4, 11],
                'class_id': 'C114',
                'class_label': '2C_11^4',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [4, 11]}},
                'index': 7,
                'inverse': 8,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_11^4+', 'root': 'C_11^4', 'sense': '+'},
                'order': 11,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_11^4'
            },
            {
                'angle': [7, 11],
                'class_id': 'C114',
                'class_label': '2C_11^4',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-4, 11]}},
                'index': 8,
                'inverse': 7,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_11^4-', 'root': 'C_11^4', 'sense': '-'},
                'order': 11,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_11^7'
            },
            {
                'angle': [5, 11],
                'class_id': 'C115',
                'class_label': '2C_11^5',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [5, 11]}},
                'index': 9,
                'inverse': 10,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_11^5+', 'root': 'C_11^5', 'sense': '+'},
                'order': 11,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_11^5'
            },
            {
                'angle': [6, 11],
                'class_id': 'C115',
                'class_label': '2C_11^5',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-5, 11]}},
                'index': 10,
                'inverse': 9,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_11^5-', 'root': 'C_11^5', 'sense': '-'},
                'order': 11,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_11^6'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [1, 2]}},
                'index': 11,
                'inverse': 11,
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 1, 'name': 'C_2(1)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [-9, 22]}},
                'index': 12,
                'inverse': 12,
                'matrix': [
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44))),
                        (Rational(1,2) + Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 2, 'name': 'C_2(2)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44))),
                        Rational(0,1)
                    ],
                    'kind': 'axis'
                },
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [-7, 22]}},
                'index': 13,
                'inverse': 13,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 3, 'name': 'C_2(3)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44))),
                        Rational(0,1)
                    ],
                    'kind': 'axis'
                },
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [-5, 22]}},
                'index': 14,
                'inverse': 14,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 4, 'name': 'C_2(4)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(0,1)
                    ],
                    'kind': 'axis'
                },
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [-3, 22]}},
                'index': 15,
                'inverse': 15,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 5, 'name': 'C_2(5)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    'kind': 'axis'
                },
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [-1, 22]}},
                'index': 16,
                'inverse': 16,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 6, 'name': 'C_2(6)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    'kind': 'axis'
                },
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [1, 22]}},
                'index': 17,
                'inverse': 17,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 7, 'name': 'C_2(7)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(11,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    'kind': 'axis'
                },
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [3, 22]}},
                'index': 18,
                'inverse': 18,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 8, 'name': 'C_2(8)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    'kind': 'axis'
                },
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [5, 22]}},
                'index': 19,
                'inverse': 19,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(11,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(11,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 9, 'name': 'C_2(9)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(0,1)
                    ],
                    'kind': 'axis'
                },
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [7, 22]}},
                'index': 20,
                'inverse': 20,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 10, 'name': 'C_2(10)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44))),
                        Rational(0,1)
                    ],
                    'kind': 'axis'
                },
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '11C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [9, 22]}},
                'index': 21,
                'inverse': 21,
                'matrix': [
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44))),
                        (Rational(1,2) + Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 11, 'axis_index': 11, 'name': 'C_2(11)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44))),
                        Rational(0,1)
                    ],
                    'kind': 'axis'
                },
                'symbol': 'C_2'
            }
        ],
        'multiplication_table': [
            [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
            [1, 3, 0, 5, 2, 7, 4, 9, 6, 10, 8, 21, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
            [2, 0, 4, 1, 6, 3, 8, 5, 10, 7, 9, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 11],
            [3, 5, 1, 7, 0, 9, 2, 10, 4, 8, 6, 20, 21, 11, 12, 13, 14, 15, 16, 17, 18, 19],
            [4, 2, 6, 0, 8, 1, 10, 3, 9, 5, 7, 13, 14, 15, 16, 17, 18, 19, 20, 21, 11, 12],
            [5, 7, 3, 9, 1, 10, 0, 8, 2, 6, 4, 19, 20, 21, 11, 12, 13, 14, 15, 16, 17, 18],
            [6, 4, 8, 2, 10, 0, 9, 1, 7, 3, 5, 14, 15, 16, 17, 18, 19, 20, 21, 11, 12, 13],
            [7, 9, 5, 10, 3, 8, 1, 6, 0, 4, 2, 18, 19, 20, 21, 11, 12, 13, 14, 15, 16, 17],
            [8, 6, 10, 4, 9, 2, 7, 0, 5, 1, 3, 15, 16, 17, 18, 19, 20, 21, 11, 12, 13, 14],
            [9, 10, 7, 8, 5, 6, 3, 4, 1, 2, 0, 17, 18, 19, 20, 21, 11, 12, 13, 14, 15, 16],
            [10, 8, 9, 6, 7, 4, 5, 2, 3, 0, 1, 16, 17, 18, 19, 20, 21, 11, 12, 13, 14, 15],
            [11, 12, 21, 13, 20, 14, 19, 15, 18, 16, 17, 0, 1, 3, 5, 7, 9, 10, 8, 6, 4, 2],
            [12, 13, 11, 14, 21, 15, 20, 16, 19, 17, 18, 2, 0, 1, 3, 5, 7, 9, 10, 8, 6, 4],
            [13, 14, 12, 15, 11, 16, 21, 17, 20, 18, 19, 4, 2, 0, 1, 3, 5, 7, 9, 10, 8, 6],
            [14, 15, 13, 16, 12, 17, 11, 18, 21, 19, 20, 6, 4, 2, 0, 1, 3, 5, 7, 9, 10, 8],
            [15, 16, 14, 17, 13, 18, 12, 19, 11, 20, 21, 8, 6, 4, 2, 0, 1, 3, 5, 7, 9, 10],
            [16, 17, 15, 18, 14, 19, 13, 20, 12, 21, 11, 10, 8, 6, 4, 2, 0, 1, 3, 5, 7, 9],
            [17, 18, 16, 19, 15, 20, 14, 21, 13, 11, 12, 9, 10, 8, 6, 4, 2, 0, 1, 3, 5, 7],
            [18, 19, 17, 20, 16, 21, 15, 11, 14, 12, 13, 7, 9, 10, 8, 6, 4, 2, 0, 1, 3, 5],
            [19, 20, 18, 21, 17, 11, 16, 12, 15, 13, 14, 5, 7, 9, 10, 8, 6, 4, 2, 0, 1, 3],
            [20, 21, 19, 11, 18, 12, 17, 13, 16, 14, 15, 3, 5, 7, 9, 10, 8, 6, 4, 2, 0, 1],
            [21, 11, 20, 12, 19, 13, 18, 14, 17, 15, 16, 1, 3, 5, 7, 9, 10, 8, 6, 4, 2, 0]
        ]
    },
    'fundamental_domain': {
        'cell': {
            'facets': [
                {
                    'angle': [1, 11],
                    'distance': (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    'element': 1,
                    'inverse': 2,
                    'unit_axis': [Rational(0,1), Rational(0,1), Rational(1,1)]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 11,
                    'inverse': 11,
                    'unit_axis': [Rational(1,1), Rational(0,1), Rational(0,1)]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 12,
                    'inverse': 12,
                    'unit_axis': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44))),
                        Rational(0,1)
                    ]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 13,
                    'inverse': 13,
                    'unit_axis': [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44))),
                        Rational(0,1)
                    ]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 14,
                    'inverse': 14,
                    'unit_axis': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(0,1)
                    ]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 15,
                    'inverse': 15,
                    'unit_axis': [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 16,
                    'inverse': 16,
                    'unit_axis': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 17,
                    'inverse': 17,
                    'unit_axis': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(11,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 18,
                    'inverse': 18,
                    'unit_axis': [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 19,
                    'inverse': 19,
                    'unit_axis': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(0,1)
                    ]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 20,
                    'inverse': 20,
                    'unit_axis': [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44))),
                        Rational(0,1)
                    ]
                },
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 21,
                    'inverse': 21,
                    'unit_axis': [
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44))),
                        Rational(0,1)
                    ]
                }
            ],
            'shape': 'prism',
            'vertices': [
                [
                    Rational(0,1),
                    (Rational(20,11)*exp(2*pi*I*Rational(1,44)) + Rational(-18,11)*exp(2*pi*I*Rational(3,44)) + Rational(16,11)*exp(2*pi*I*Rational(5,44)) + Rational(-14,11)*exp(2*pi*I*Rational(7,44)) + Rational(12,11)*exp(2*pi*I*Rational(9,44)) + Rational(-10,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(7,11)*exp(2*pi*I*Rational(3,44)) + Rational(-5,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(7,11)*exp(2*pi*I*Rational(17,44)) + Rational(-9,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(7,11)*exp(2*pi*I*Rational(3,44)) + Rational(-5,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(7,11)*exp(2*pi*I*Rational(17,44)) + Rational(-9,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(5,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-7,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(5,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-7,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(1,1),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(-1,1),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(1,1),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(-1,1),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-5,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(7,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-5,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(7,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-7,11)*exp(2*pi*I*Rational(3,44)) + Rational(5,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-7,11)*exp(2*pi*I*Rational(17,44)) + Rational(9,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-7,11)*exp(2*pi*I*Rational(3,44)) + Rational(5,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-7,11)*exp(2*pi*I*Rational(17,44)) + Rational(9,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(0,1),
                    (Rational(-20,11)*exp(2*pi*I*Rational(1,44)) + Rational(18,11)*exp(2*pi*I*Rational(3,44)) + Rational(-16,11)*exp(2*pi*I*Rational(5,44)) + Rational(14,11)*exp(2*pi*I*Rational(7,44)) + Rational(-12,11)*exp(2*pi*I*Rational(9,44)) + Rational(10,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(0,1),
                    (Rational(20,11)*exp(2*pi*I*Rational(1,44)) + Rational(-18,11)*exp(2*pi*I*Rational(3,44)) + Rational(16,11)*exp(2*pi*I*Rational(5,44)) + Rational(-14,11)*exp(2*pi*I*Rational(7,44)) + Rational(12,11)*exp(2*pi*I*Rational(9,44)) + Rational(-10,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(7,11)*exp(2*pi*I*Rational(3,44)) + Rational(-5,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(7,11)*exp(2*pi*I*Rational(17,44)) + Rational(-9,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(7,11)*exp(2*pi*I*Rational(3,44)) + Rational(-5,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(7,11)*exp(2*pi*I*Rational(17,44)) + Rational(-9,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(5,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-7,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(5,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-7,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(1,1),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(-1,1),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(10,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(1,1),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(-1,1),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(5,11)) + Rational(-1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(5,11)) + Rational(1,1)*exp(2*pi*I*Rational(6,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(4,11)) + Rational(-1,1)*exp(2*pi*I*Rational(7,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(4,11)) + Rational(1,1)*exp(2*pi*I*Rational(7,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(2,11)) + Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11)) + Rational(1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-5,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(7,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,11)) + Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11)) + Rational(-1,1)*exp(2*pi*I*Rational(9,11))),
                    (Rational(2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-5,11)*exp(2*pi*I*Rational(5,44)) + Rational(3,11)*exp(2*pi*I*Rational(7,44)) + Rational(-1,11)*exp(2*pi*I*Rational(9,44)) + Rational(-1,11)*exp(2*pi*I*Rational(11,44)) + Rational(3,11)*exp(2*pi*I*Rational(13,44)) + Rational(-5,11)*exp(2*pi*I*Rational(15,44)) + Rational(7,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,11)) + Rational(-1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-7,11)*exp(2*pi*I*Rational(3,44)) + Rational(5,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-7,11)*exp(2*pi*I*Rational(17,44)) + Rational(9,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    (Rational(1,1)*exp(2*pi*I*Rational(3,11)) + Rational(1,1)*exp(2*pi*I*Rational(8,11))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(-7,11)*exp(2*pi*I*Rational(3,44)) + Rational(5,11)*exp(2*pi*I*Rational(5,44)) + Rational(-3,11)*exp(2*pi*I*Rational(7,44)) + Rational(1,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(-3,11)*exp(2*pi*I*Rational(13,44)) + Rational(5,11)*exp(2*pi*I*Rational(15,44)) + Rational(-7,11)*exp(2*pi*I*Rational(17,44)) + Rational(9,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ],
                [
                    Rational(0,1),
                    (Rational(-20,11)*exp(2*pi*I*Rational(1,44)) + Rational(18,11)*exp(2*pi*I*Rational(3,44)) + Rational(-16,11)*exp(2*pi*I*Rational(5,44)) + Rational(14,11)*exp(2*pi*I*Rational(7,44)) + Rational(-12,11)*exp(2*pi*I*Rational(9,44)) + Rational(10,11)*exp(2*pi*I*Rational(11,44)) + Rational(-8,11)*exp(2*pi*I*Rational(13,44)) + Rational(6,11)*exp(2*pi*I*Rational(15,44)) + Rational(-4,11)*exp(2*pi*I*Rational(17,44)) + Rational(2,11)*exp(2*pi*I*Rational(19,44))),
                    (Rational(-2,11)*exp(2*pi*I*Rational(1,44)) + Rational(4,11)*exp(2*pi*I*Rational(3,44)) + Rational(-6,11)*exp(2*pi*I*Rational(5,44)) + Rational(8,11)*exp(2*pi*I*Rational(7,44)) + Rational(-10,11)*exp(2*pi*I*Rational(9,44)) + Rational(1,11)*exp(2*pi*I*Rational(11,44)) + Rational(8,11)*exp(2*pi*I*Rational(13,44)) + Rational(-6,11)*exp(2*pi*I*Rational(15,44)) + Rational(4,11)*exp(2*pi*I*Rational(17,44)) + Rational(-2,11)*exp(2*pi*I*Rational(19,44)))
                ]
            ]
        },
        'components': ['proper', 'improper'],
        'harmonics': {
            'blocks': 'rotation/D11#/subduction_basis',
            'count': [
                {'J': 0, 'harmonics': 1, 'invariants': 1, 'p': 1},
                {'J': 0, 'harmonics': 1, 'invariants': 1, 'p': -1},
                {'J': 1, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 1, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 2, 'harmonics': 5, 'invariants': 1, 'p': 1},
                {'J': 2, 'harmonics': 5, 'invariants': 1, 'p': -1},
                {'J': 3, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 3, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 4, 'harmonics': 9, 'invariants': 1, 'p': 1},
                {'J': 4, 'harmonics': 9, 'invariants': 1, 'p': -1},
                {'J': 5, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 5, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 6, 'harmonics': 13, 'invariants': 1, 'p': 1},
                {'J': 6, 'harmonics': 13, 'invariants': 1, 'p': -1},
                {'J': 7, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 7, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 8, 'harmonics': 17, 'invariants': 1, 'p': 1},
                {'J': 8, 'harmonics': 17, 'invariants': 1, 'p': -1},
                {'J': 9, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 9, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 10, 'harmonics': 21, 'invariants': 1, 'p': 1},
                {'J': 10, 'harmonics': 21, 'invariants': 1, 'p': -1}
            ],
            'determinant': 'A1',
            'euler': 'rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler',
            'generating_function': {
                'denominator': [2, 2, 11, 11],
                'numerators': [
                    {
                        'coefficients': [1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 21, 25, -25, -21, 0, 0, 0, 0, 0, 0, 0, 0, -3, 0, -1],
                        'irrep_id': 'A1',
                        'parity': '(-1)^J'
                    },
                    {
                        'coefficients': [1, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 21, 25, -25, -21, 0, 0, 0, 0, 0, 0, 0, 0, -3, 0, -1],
                        'irrep_id': 'A1',
                        'parity': '-(-1)^J'
                    }
                ]
            },
            'norm': {
                'divisor': {'coefficient': 2, 'constant': 1, 'index_symbol': 'J'},
                'rule': 'the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)',
                'volume': 'rotation/D11#/fundamental_domain/volumes/domain'
            },
            'rule': "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
            'trivial': 'A1'
        },
        'space': {
            'lens': {'reason': 'not-defined-for-family', 'value': None},
            'name': 'prism space'
        },
        'volumes': {
            'cell': {'coefficient': [4, 11], 'dimension': 3, 'pi_power': 2},
            'domain': {'coefficient': [8, 11], 'dimension': 3, 'pi_power': 2},
            'group': {'coefficient': [22, 1], 'dimension': 0, 'pi_power': 0},
            'o3': {'coefficient': [16, 1], 'dimension': 3, 'pi_power': 2}
        }
    },
    'fusion': {
        'identity': 'A1',
        'irreps': ['A1', 'A2', 'E1', 'E2', 'E3', 'E4', 'E5'],
        'kind': 'table',
        'n_irreps': 7,
        'products': [
            {
                'a': 'A1',
                'antisymmetric': [],
                'b': 'A1',
                'diagonal': True,
                'display': 'A_1',
                'symmetric': [{'irrep': 'A1', 'mult': 1}],
                'terms': [{'irrep': 'A1', 'mult': 1}]
            },
            {
                'a': 'A1',
                'b': 'A2',
                'diagonal': False,
                'display': 'A_2',
                'terms': [{'irrep': 'A2', 'mult': 1}]
            },
            {
                'a': 'A1',
                'b': 'E1',
                'diagonal': False,
                'display': 'E_1',
                'terms': [{'irrep': 'E1', 'mult': 1}]
            },
            {
                'a': 'A1',
                'b': 'E2',
                'diagonal': False,
                'display': 'E_2',
                'terms': [{'irrep': 'E2', 'mult': 1}]
            },
            {
                'a': 'A1',
                'b': 'E3',
                'diagonal': False,
                'display': 'E_3',
                'terms': [{'irrep': 'E3', 'mult': 1}]
            },
            {
                'a': 'A1',
                'b': 'E4',
                'diagonal': False,
                'display': 'E_4',
                'terms': [{'irrep': 'E4', 'mult': 1}]
            },
            {
                'a': 'A1',
                'b': 'E5',
                'diagonal': False,
                'display': 'E_5',
                'terms': [{'irrep': 'E5', 'mult': 1}]
            },
            {
                'a': 'A2',
                'antisymmetric': [],
                'b': 'A2',
                'diagonal': True,
                'display': 'A_1',
                'symmetric': [{'irrep': 'A1', 'mult': 1}],
                'terms': [{'irrep': 'A1', 'mult': 1}]
            },
            {
                'a': 'A2',
                'b': 'E1',
                'diagonal': False,
                'display': 'E_1',
                'terms': [{'irrep': 'E1', 'mult': 1}]
            },
            {
                'a': 'A2',
                'b': 'E2',
                'diagonal': False,
                'display': 'E_2',
                'terms': [{'irrep': 'E2', 'mult': 1}]
            },
            {
                'a': 'A2',
                'b': 'E3',
                'diagonal': False,
                'display': 'E_3',
                'terms': [{'irrep': 'E3', 'mult': 1}]
            },
            {
                'a': 'A2',
                'b': 'E4',
                'diagonal': False,
                'display': 'E_4',
                'terms': [{'irrep': 'E4', 'mult': 1}]
            },
            {
                'a': 'A2',
                'b': 'E5',
                'diagonal': False,
                'display': 'E_5',
                'terms': [{'irrep': 'E5', 'mult': 1}]
            },
            {
                'a': 'E1',
                'antisymmetric': [{'irrep': 'A2', 'mult': 1}],
                'b': 'E1',
                'diagonal': True,
                'display': 'A_1 + {A_2} + E_2',
                'symmetric': [{'irrep': 'A1', 'mult': 1}, {'irrep': 'E2', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1', 'mult': 1},
                    {'irrep': 'A2', 'mult': 1},
                    {'irrep': 'E2', 'mult': 1}
                ]
            },
            {
                'a': 'E1',
                'b': 'E2',
                'diagonal': False,
                'display': 'E_1 + E_3',
                'terms': [{'irrep': 'E1', 'mult': 1}, {'irrep': 'E3', 'mult': 1}]
            },
            {
                'a': 'E1',
                'b': 'E3',
                'diagonal': False,
                'display': 'E_2 + E_4',
                'terms': [{'irrep': 'E2', 'mult': 1}, {'irrep': 'E4', 'mult': 1}]
            },
            {
                'a': 'E1',
                'b': 'E4',
                'diagonal': False,
                'display': 'E_3 + E_5',
                'terms': [{'irrep': 'E3', 'mult': 1}, {'irrep': 'E5', 'mult': 1}]
            },
            {
                'a': 'E1',
                'b': 'E5',
                'diagonal': False,
                'display': 'E_4 + E_5',
                'terms': [{'irrep': 'E4', 'mult': 1}, {'irrep': 'E5', 'mult': 1}]
            },
            {
                'a': 'E2',
                'antisymmetric': [{'irrep': 'A2', 'mult': 1}],
                'b': 'E2',
                'diagonal': True,
                'display': 'A_1 + {A_2} + E_4',
                'symmetric': [{'irrep': 'A1', 'mult': 1}, {'irrep': 'E4', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1', 'mult': 1},
                    {'irrep': 'A2', 'mult': 1},
                    {'irrep': 'E4', 'mult': 1}
                ]
            },
            {
                'a': 'E2',
                'b': 'E3',
                'diagonal': False,
                'display': 'E_1 + E_5',
                'terms': [{'irrep': 'E1', 'mult': 1}, {'irrep': 'E5', 'mult': 1}]
            },
            {
                'a': 'E2',
                'b': 'E4',
                'diagonal': False,
                'display': 'E_2 + E_5',
                'terms': [{'irrep': 'E2', 'mult': 1}, {'irrep': 'E5', 'mult': 1}]
            },
            {
                'a': 'E2',
                'b': 'E5',
                'diagonal': False,
                'display': 'E_3 + E_4',
                'terms': [{'irrep': 'E3', 'mult': 1}, {'irrep': 'E4', 'mult': 1}]
            },
            {
                'a': 'E3',
                'antisymmetric': [{'irrep': 'A2', 'mult': 1}],
                'b': 'E3',
                'diagonal': True,
                'display': 'A_1 + {A_2} + E_5',
                'symmetric': [{'irrep': 'A1', 'mult': 1}, {'irrep': 'E5', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1', 'mult': 1},
                    {'irrep': 'A2', 'mult': 1},
                    {'irrep': 'E5', 'mult': 1}
                ]
            },
            {
                'a': 'E3',
                'b': 'E4',
                'diagonal': False,
                'display': 'E_1 + E_4',
                'terms': [{'irrep': 'E1', 'mult': 1}, {'irrep': 'E4', 'mult': 1}]
            },
            {
                'a': 'E3',
                'b': 'E5',
                'diagonal': False,
                'display': 'E_2 + E_3',
                'terms': [{'irrep': 'E2', 'mult': 1}, {'irrep': 'E3', 'mult': 1}]
            },
            {
                'a': 'E4',
                'antisymmetric': [{'irrep': 'A2', 'mult': 1}],
                'b': 'E4',
                'diagonal': True,
                'display': 'A_1 + {A_2} + E_3',
                'symmetric': [{'irrep': 'A1', 'mult': 1}, {'irrep': 'E3', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1', 'mult': 1},
                    {'irrep': 'A2', 'mult': 1},
                    {'irrep': 'E3', 'mult': 1}
                ]
            },
            {
                'a': 'E4',
                'b': 'E5',
                'diagonal': False,
                'display': 'E_1 + E_2',
                'terms': [{'irrep': 'E1', 'mult': 1}, {'irrep': 'E2', 'mult': 1}]
            },
            {
                'a': 'E5',
                'antisymmetric': [{'irrep': 'A2', 'mult': 1}],
                'b': 'E5',
                'diagonal': True,
                'display': 'A_1 + {A_2} + E_1',
                'symmetric': [{'irrep': 'A1', 'mult': 1}, {'irrep': 'E1', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1', 'mult': 1},
                    {'irrep': 'A2', 'mult': 1},
                    {'irrep': 'E1', 'mult': 1}
                ]
            }
        ]
    },
    'group': {
        'abstract_type': 'Dih(22)',
        'allowed_properties': [
            {'jahn': 'e[V2]', 'properties': ['optical activity'], 'spaces': ['axial-2']},
            {
                'jahn': '{V2}V',
                'properties': ['the dielectric tensor to first order in the wave vector'],
                'spaces': ['polar-1', 'axial-2']
            },
            {
                'jahn': 'V[V2]',
                'properties': [
                    'piezoelectricity',
                    'the Pockels effect',
                    'the real part of second-harmonic generation',
                    'the real part of optical rectification',
                    'the magnetoelectric effect quadratic in the magnetic field'
                ],
                'spaces': ['piezoelectric']
            },
            {
                'jahn': 'V3',
                'properties': ['the real part of the second-order susceptibility'],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            },
            {
                'jahn': 'e[V2]V',
                'properties': ['electrogyration'],
                'spaces': ['electrogyration']
            },
            {
                'jahn': 'eV[V2]',
                'properties': ['the imaginary part of second-harmonic generation by a magnetic dipole'],
                'spaces': ['piezoelectric']
            }
        ],
        'alternative_names': [],
        'altmann_T': {'reason': 'not-in-source', 'value': None},
        'automorphisms': {
            'class_orbits': [['E'], ['C11', 'C112', 'C113', 'C114', 'C115'], ['C2']],
            'induced_class_orbits': [['E'], ['C11'], ['C112'], ['C113'], ['C114'], ['C115'], ['C2']],
            'induced_irrep_orbits': [['A1'], ['A2'], ['E1'], ['E2'], ['E3'], ['E4'], ['E5']],
            'induced_order': 22,
            'inner_order': 22,
            'irrep_orbits': [['A1'], ['A2'], ['E1', 'E2', 'E3', 'E4', 'E5']],
            'order': 110,
            'outer_order': 5
        },
        'center': {'index': 22, 'node': 'n00', 'o3_class': 'C1', 'order': 1, 'schoenflies': 'C_1'},
        'centralizer': {'normalizer_index': 22, 'schoenflies': 'C_2h'},
        'commutator_subgroup': {'index': 2, 'node': 'n02', 'o3_class': 'C11', 'order': 11, 'schoenflies': 'C_11'},
        'contains_inversion': False,
        'contains_sigma_h': False,
        'conway_smith': '+D_22',
        'crystal_family': {'reason': 'not-defined-for-family', 'value': None},
        'crystal_system': {'reason': 'not-defined-for-family', 'value': None},
        'crystallographic': False,
        'determinant_character': 'A1',
        'family': {'N': 11, 'name': 'Dn'},
        'gap_smallgroup_id': [22, 1],
        'hermann_mauguin': '112',
        'hk': {'reason': 'not-defined-for-family', 'value': None},
        'ihrig_golubitsky': 'D_11',
        'lattices': {'reason': 'not-defined-for-family', 'value': None},
        'laue_class': {'index': 2, 'schoenflies': 'D_11d'},
        'normalizer': {'index': 4, 'schoenflies': 'D_22h'},
        'o3_conjugates': [],
        'olive': 'D_11',
        'orbifold': '2211',
        'order': 22,
        'polar': False,
        'principal_axis': [0, 0, 1],
        'product_form': {
            'count': {'direct': 0, 'semidirect': 1},
            'decomposable': True,
            'direct': [],
            'rotation_subgroup': {
                'improper_complements': [],
                'index': 1,
                'node': 'n03',
                'o3_class': 'D11',
                'schoenflies': 'D_11'
            },
            'semidirect': [
                {
                    'H': {
                        'class_ids': ['C11', 'C112', 'C113', 'C114', 'C115', 'E'],
                        'class_size': 1,
                        'node': 'n02',
                        'o3_class': 'C11',
                        'order': 11,
                        'schoenflies': 'C_11'
                    },
                    'K': {
                        'class_ids': ['C2', 'E'],
                        'class_size': 11,
                        'node': 'n01',
                        'o3_class': 'C2',
                        'order': 2,
                        'schoenflies': 'C_2'
                    },
                    'symbol': 'C_11 : C_2'
                }
            ]
        },
        'rotation_subgroup': 'D_11',
        'schoenflies': 'D_11',
        'schur_multiplier': {'invariants': [], 'order': 1, 'other_classes': 0, 'spinor_class': 'trivial'},
        'symmetry_number': 22,
        'type': 'I'
    },
    'invariants': {
        'hilbert_series': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
        'polynomial_ring': False,
        'polynomials': [
            {
                'degree': 2,
                'generator': True,
                'poly': {'0,0,2': Rational(1,1), '0,2,0': Rational(1,1), '2,0,0': Rational(1,1)},
                'primary': True
            },
            {
                'degree': 2,
                'generator': True,
                'poly': {'0,0,2': Rational(-2,1), '0,2,0': Rational(1,1), '2,0,0': Rational(1,1)},
                'primary': True
            },
            {
                'degree': 11,
                'generator': True,
                'poly': {
                    '1,10,0': Rational(-11,1),
                    '11,0,0': Rational(1,1),
                    '3,8,0': Rational(165,1),
                    '5,6,0': Rational(-462,1),
                    '7,4,0': Rational(330,1),
                    '9,2,0': Rational(-55,1)
                },
                'primary': True
            },
            {
                'degree': 12,
                'generator': True,
                'poly': {
                    '0,11,1': Rational(-1,1),
                    '10,1,1': Rational(11,1),
                    '2,9,1': Rational(55,1),
                    '4,7,1': Rational(-330,1),
                    '6,5,1': Rational(462,1),
                    '8,3,1': Rational(-165,1)
                },
                'primary': False
            }
        ],
        'vector_pairs': [
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 2},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 4},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 6},
                    {'a': 2, 'b': 1, 'count': 1},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 3},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 4},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 10},
                    {'a': 4, 'b': 1, 'count': 2},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 6}
                ],
                'kinds': ['polar', 'polar'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'0,1,0;0,1,0': Rational(1,1), '1,0,0;1,0,0': Rational(1,1)},
                            {'0,0,1;0,0,1': Rational(1,1)}
                        ]
                    },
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
                                '0,1,0;0,3,0': Rational(1,1),
                                '0,1,0;2,1,0': Rational(1,1),
                                '1,0,0;1,2,0': Rational(1,1),
                                '1,0,0;3,0,0': Rational(1,1)
                            },
                            {'0,1,0;0,1,2': Rational(1,1), '1,0,0;1,0,2': Rational(1,1)},
                            {'0,0,1;0,2,1': Rational(1,1), '0,0,1;2,0,1': Rational(1,1)},
                            {'0,0,1;0,0,3': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [{'0,1,1;1,0,0': Rational(-1,1), '1,0,1;0,1,0': Rational(1,1)}]
                    },
                    {
                        'a': 2,
                        'b': 2,
                        'basis': [
                            {
                                '0,2,0;0,2,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(2,1),
                                '2,0,0;2,0,0': Rational(1,1)
                            },
                            {
                                '0,2,0;2,0,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(-2,1),
                                '2,0,0;0,2,0': Rational(1,1)
                            },
                            {'0,2,0;0,0,2': Rational(1,1), '2,0,0;0,0,2': Rational(1,1)},
                            {'0,1,1;0,1,1': Rational(1,1), '1,0,1;1,0,1': Rational(1,1)},
                            {'0,0,2;0,2,0': Rational(1,1), '0,0,2;2,0,0': Rational(1,1)},
                            {'0,0,2;0,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;0,1,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(1,1),
                                '2,1,0;0,1,0': Rational(1,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            },
                            {'0,2,1;0,0,1': Rational(1,1), '2,0,1;0,0,1': Rational(1,1)},
                            {'0,1,2;0,1,0': Rational(1,1), '1,0,2;1,0,0': Rational(1,1)},
                            {'0,0,3;0,0,1': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 2},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 4},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 6},
                    {'a': 2, 'b': 1, 'count': 1},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 3},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 4},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 10},
                    {'a': 4, 'b': 1, 'count': 2},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 6}
                ],
                'kinds': ['polar', 'axial'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'0,1,0;0,1,0': Rational(1,1), '1,0,0;1,0,0': Rational(1,1)},
                            {'0,0,1;0,0,1': Rational(1,1)}
                        ]
                    },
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
                                '0,1,0;0,3,0': Rational(1,1),
                                '0,1,0;2,1,0': Rational(1,1),
                                '1,0,0;1,2,0': Rational(1,1),
                                '1,0,0;3,0,0': Rational(1,1)
                            },
                            {'0,1,0;0,1,2': Rational(1,1), '1,0,0;1,0,2': Rational(1,1)},
                            {'0,0,1;0,2,1': Rational(1,1), '0,0,1;2,0,1': Rational(1,1)},
                            {'0,0,1;0,0,3': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [{'0,1,1;1,0,0': Rational(-1,1), '1,0,1;0,1,0': Rational(1,1)}]
                    },
                    {
                        'a': 2,
                        'b': 2,
                        'basis': [
                            {
                                '0,2,0;0,2,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(2,1),
                                '2,0,0;2,0,0': Rational(1,1)
                            },
                            {
                                '0,2,0;2,0,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(-2,1),
                                '2,0,0;0,2,0': Rational(1,1)
                            },
                            {'0,2,0;0,0,2': Rational(1,1), '2,0,0;0,0,2': Rational(1,1)},
                            {'0,1,1;0,1,1': Rational(1,1), '1,0,1;1,0,1': Rational(1,1)},
                            {'0,0,2;0,2,0': Rational(1,1), '0,0,2;2,0,0': Rational(1,1)},
                            {'0,0,2;0,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;0,1,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(1,1),
                                '2,1,0;0,1,0': Rational(1,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            },
                            {'0,2,1;0,0,1': Rational(1,1), '2,0,1;0,0,1': Rational(1,1)},
                            {'0,1,2;0,1,0': Rational(1,1), '1,0,2;1,0,0': Rational(1,1)},
                            {'0,0,3;0,0,1': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 2},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 4},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 6},
                    {'a': 2, 'b': 1, 'count': 1},
                    {'a': 2, 'b': 2, 'count': 6},
                    {'a': 2, 'b': 3, 'count': 3},
                    {'a': 2, 'b': 4, 'count': 10},
                    {'a': 3, 'b': 1, 'count': 4},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 10},
                    {'a': 4, 'b': 1, 'count': 2},
                    {'a': 4, 'b': 2, 'count': 10},
                    {'a': 5, 'b': 1, 'count': 6}
                ],
                'kinds': ['axial', 'axial'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'0,1,0;0,1,0': Rational(1,1), '1,0,0;1,0,0': Rational(1,1)},
                            {'0,0,1;0,0,1': Rational(1,1)}
                        ]
                    },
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
                                '0,1,0;0,3,0': Rational(1,1),
                                '0,1,0;2,1,0': Rational(1,1),
                                '1,0,0;1,2,0': Rational(1,1),
                                '1,0,0;3,0,0': Rational(1,1)
                            },
                            {'0,1,0;0,1,2': Rational(1,1), '1,0,0;1,0,2': Rational(1,1)},
                            {'0,0,1;0,2,1': Rational(1,1), '0,0,1;2,0,1': Rational(1,1)},
                            {'0,0,1;0,0,3': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [{'0,1,1;1,0,0': Rational(-1,1), '1,0,1;0,1,0': Rational(1,1)}]
                    },
                    {
                        'a': 2,
                        'b': 2,
                        'basis': [
                            {
                                '0,2,0;0,2,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(2,1),
                                '2,0,0;2,0,0': Rational(1,1)
                            },
                            {
                                '0,2,0;2,0,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(-2,1),
                                '2,0,0;0,2,0': Rational(1,1)
                            },
                            {'0,2,0;0,0,2': Rational(1,1), '2,0,0;0,0,2': Rational(1,1)},
                            {'0,1,1;0,1,1': Rational(1,1), '1,0,1;1,0,1': Rational(1,1)},
                            {'0,0,2;0,2,0': Rational(1,1), '0,0,2;2,0,0': Rational(1,1)},
                            {'0,0,2;0,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,3,0;0,1,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(1,1),
                                '2,1,0;0,1,0': Rational(1,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            },
                            {'0,2,1;0,0,1': Rational(1,1), '2,0,1;0,0,1': Rational(1,1)},
                            {'0,1,2;0,1,0': Rational(1,1), '1,0,2;1,0,0': Rational(1,1)},
                            {'0,0,3;0,0,1': Rational(1,1)}
                        ]
                    }
                ]
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/D11.json.gz',
        'levels': [
            {
                'dimension': 1,
                'level': 'A1',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 0, 1, 0, 1]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'A2',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 0, 1, 0, 1]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E1',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'irrep': 'E2', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [1, 2], 'polar': [1, 2]}
                },
                'rows': {'axial': {'count': [1, 1, 2, 2, 2]}, 'polar': {'count': [1, 1, 2, 2, 2]}},
                'series': {
                    'axial': {'denominator': [1, 11], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                    'polar': {'denominator': [1, 11], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E2',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'irrep': 'E4', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [1], 'polar': [1]}
                },
                'rows': {'axial': {'count': [1, 1, 1, 1, 2]}, 'polar': {'count': [1, 1, 1, 1, 2]}},
                'series': {
                    'axial': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1]},
                    'polar': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E3',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'irrep': 'E5', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 1,
                    'octupolar': 0,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [1], 'polar': [1]}
                },
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [1, 11], 'numerator': [1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E4',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'irrep': 'E3', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 1,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 1,
                    'octupolar': 2,
                    'operator_span': 1,
                    'splits_first_order': {'axial': [1], 'polar': [1]}
                },
                'rows': {'axial': {'count': [1, 1, 1, 2, 2]}, 'polar': {'count': [1, 1, 1, 2, 2]}},
                'series': {
                    'axial': {'denominator': [1, 11], 'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]},
                    'polar': {'denominator': [1, 11], 'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E5',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'irrep': 'E1', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1, 2], 'polar': [1, 2]}
                },
                'rows': {'axial': {'count': [1, 2, 2, 2, 2]}, 'polar': {'count': [1, 2, 2, 2, 2]}},
                'series': {
                    'axial': {'denominator': [1, 11], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]},
                    'polar': {'denominator': [1, 11], 'numerator': [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]}
                }
            },
            {
                'dimension': 3,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 2},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'irrep': 'E1', 'multiplicity': 2},
                        {'irrep': 'E2', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 5,
                    'splits_first_order': {'axial': [0, 1, 2], 'polar': [0, 1, 2]}
                },
                'rows': {'axial': {'count': [2, 3, 5, 4, 5]}, 'polar': {'count': [2, 3, 5, 4, 5]}},
                'series': {
                    'axial': {'denominator': [2, 11], 'numerator': [2, 3, 3, 1, 0, 0, 0, 0, 0, 1, 3, 3, 2]},
                    'polar': {'denominator': [2, 11], 'numerator': [2, 3, 3, 1, 0, 0, 0, 0, 0, 1, 3, 3, 2]}
                }
            },
            {
                'dimension': 5,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 3},
                        {'irrep': 'A2', 'multiplicity': 2},
                        {'irrep': 'E1', 'multiplicity': 4},
                        {'irrep': 'E2', 'multiplicity': 3},
                        {'irrep': 'E3', 'multiplicity': 2},
                        {'irrep': 'E4', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 10,
                    'splits_first_order': {'axial': [0, 1, 2], 'polar': [0, 1, 2]}
                },
                'rows': {'axial': {'count': [3, 6, 10, 11, 13]}, 'polar': {'count': [3, 6, 10, 11, 13]}},
                'series': {
                    'axial': {'denominator': [2, 11], 'numerator': [3, 6, 7, 5, 3, 1, 0, 1, 3, 5, 7, 6, 3]},
                    'polar': {'denominator': [2, 11], 'numerator': [3, 6, 7, 5, 3, 1, 0, 1, 3, 5, 7, 6, 3]}
                }
            }
        ]
    },
    'orbifold': {
        'area': [2, 11],
        'cone_points': [
            {
                'direction': [Rational(0,1), Rational(0,1), Rational(1,1)],
                'orbit': 2,
                'order': 11,
                'stabilizer_node': 'n02',
                'vertex': 0
            },
            {
                'direction': [Rational(1,1), Rational(0,1), Rational(0,1)],
                'orbit': 1,
                'order': 2,
                'stabilizer_node': 'n01',
                'vertex': 1
            },
            {
                'direction': [
                    (Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11))),
                    (Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44))),
                    Rational(0,1)
                ],
                'orbit': 1,
                'order': 2,
                'stabilizer_node': 'n01',
                'vertex': 2
            }
        ],
        'cross_cap': False,
        'euler_characteristic': [1, 11],
        'generic': {'orbit': 0, 'stabilizer_node': 'n00'},
        'mirror': {'reason': 'no-mirror', 'value': None},
        'orientable': True,
        'orientation_space': {
            'base': 'self',
            'seifert': {
                'b': -2,
                'base_orientable': True,
                'euler_number': [1, 11],
                'fibers': [
                    {'alpha': 11, 'beta': 10, 'cone_point': 0},
                    {'alpha': 2, 'beta': 1, 'cone_point': 1},
                    {'alpha': 2, 'beta': 1, 'cone_point': 2}
                ],
                'first_homology_order': 4,
                'genus': 0
            },
            'sheets': 1
        },
        'presentation': {
            'generators': [{'element': 1, 'side': 0}, {'element': 12, 'side': 1}],
            'relators': [
                {'power': 11, 'vertex_class': 0, 'word': [[0, -1]]},
                {'power': 2, 'vertex_class': 1, 'word': [[0, 1], [1, -1]]},
                {'power': 2, 'vertex_class': 2, 'word': [[1, 1]]}
            ]
        },
        'region': {
            'angles': [[2, 11], [1, 2], [1, 1], [1, 2]],
            'contains': {
                'direction': [
                    (Rational(1,2)*exp(2*pi*I*Rational(4,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(18,44))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(18,44))),
                    Rational(4,1)
                ],
                'element': 2
            },
            'sides': [
                {
                    'element': 1,
                    'from': 0,
                    'kind': 'glued',
                    'normal': [Rational(0,1), Rational(1,1), Rational(0,1)],
                    'partner': 3,
                    'sense': 'reversed',
                    'to': 1
                },
                {
                    'element': 12,
                    'from': 1,
                    'kind': 'glued',
                    'normal': [Rational(0,1), Rational(0,1), Rational(1,1)],
                    'partner': 2,
                    'sense': 'reversed',
                    'to': 2
                },
                {
                    'element': 12,
                    'from': 2,
                    'kind': 'glued',
                    'normal': [Rational(0,1), Rational(0,1), Rational(1,1)],
                    'partner': 1,
                    'sense': 'reversed',
                    'to': 3
                },
                {
                    'element': 2,
                    'from': 3,
                    'kind': 'glued',
                    'normal': [
                        (Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44))),
                        (Rational(1,2) + Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        Rational(0,1)
                    ],
                    'partner': 0,
                    'sense': 'reversed',
                    'to': 0
                }
            ],
            'vertex_classes': [
                {'angle_sum': [2, 11], 'order': 11, 'stratum': 'cone point', 'vertices': [0]},
                {'angle_sum': [1, 1], 'order': 2, 'stratum': 'cone point', 'vertices': [1, 3]},
                {'angle_sum': [1, 1], 'order': 2, 'stratum': 'cone point', 'vertices': [2]}
            ],
            'vertices': [
                [Rational(0,1), Rational(0,1), Rational(1,1)],
                [Rational(1,1), Rational(0,1), Rational(0,1)],
                [
                    (Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11))),
                    (Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44))),
                    Rational(0,1)
                ],
                [
                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                    (Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44))),
                    Rational(0,1)
                ]
            ]
        },
        'surface': 'sphere',
        'symbol': 'rotation/D11#/group/orbifold'
    },
    'permutation_representations': {
        'actions': [
            {
                'class_cycle_types': [[[1, 22]], [[11, 2]], [[11, 2]], [[11, 2]], [[11, 2]], [[11, 2]], [[2, 11]]],
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                'degree': 22,
                'fixed_dimension': 3,
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                    [1, 3, 0, 5, 2, 7, 4, 9, 6, 10, 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 11],
                    [2, 0, 4, 1, 6, 3, 8, 5, 10, 7, 9, 21, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
                    [3, 5, 1, 7, 0, 9, 2, 10, 4, 8, 6, 13, 14, 15, 16, 17, 18, 19, 20, 21, 11, 12],
                    [4, 2, 6, 0, 8, 1, 10, 3, 9, 5, 7, 20, 21, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    [5, 7, 3, 9, 1, 10, 0, 8, 2, 6, 4, 14, 15, 16, 17, 18, 19, 20, 21, 11, 12, 13],
                    [6, 4, 8, 2, 10, 0, 9, 1, 7, 3, 5, 19, 20, 21, 11, 12, 13, 14, 15, 16, 17, 18],
                    [7, 9, 5, 10, 3, 8, 1, 6, 0, 4, 2, 15, 16, 17, 18, 19, 20, 21, 11, 12, 13, 14],
                    [8, 6, 10, 4, 9, 2, 7, 0, 5, 1, 3, 18, 19, 20, 21, 11, 12, 13, 14, 15, 16, 17],
                    [9, 10, 7, 8, 5, 6, 3, 4, 1, 2, 0, 16, 17, 18, 19, 20, 21, 11, 12, 13, 14, 15],
                    [10, 8, 9, 6, 7, 4, 5, 2, 3, 0, 1, 17, 18, 19, 20, 21, 11, 12, 13, 14, 15, 16],
                    [11, 21, 12, 20, 13, 19, 14, 18, 15, 17, 16, 0, 2, 4, 6, 8, 10, 9, 7, 5, 3, 1],
                    [12, 11, 13, 21, 14, 20, 15, 19, 16, 18, 17, 1, 0, 2, 4, 6, 8, 10, 9, 7, 5, 3],
                    [13, 12, 14, 11, 15, 21, 16, 20, 17, 19, 18, 3, 1, 0, 2, 4, 6, 8, 10, 9, 7, 5],
                    [14, 13, 15, 12, 16, 11, 17, 21, 18, 20, 19, 5, 3, 1, 0, 2, 4, 6, 8, 10, 9, 7],
                    [15, 14, 16, 13, 17, 12, 18, 11, 19, 21, 20, 7, 5, 3, 1, 0, 2, 4, 6, 8, 10, 9],
                    [16, 15, 17, 14, 18, 13, 19, 12, 20, 11, 21, 9, 7, 5, 3, 1, 0, 2, 4, 6, 8, 10],
                    [17, 16, 18, 15, 19, 14, 20, 13, 21, 12, 11, 10, 9, 7, 5, 3, 1, 0, 2, 4, 6, 8],
                    [18, 17, 19, 16, 20, 15, 21, 14, 11, 13, 12, 8, 10, 9, 7, 5, 3, 1, 0, 2, 4, 6],
                    [19, 18, 20, 17, 21, 16, 11, 15, 12, 14, 13, 6, 8, 10, 9, 7, 5, 3, 1, 0, 2, 4],
                    [20, 19, 21, 18, 11, 17, 12, 16, 13, 15, 14, 4, 6, 8, 10, 9, 7, 5, 3, 1, 0, 2],
                    [21, 20, 11, 19, 12, 18, 13, 17, 14, 16, 15, 2, 4, 6, 8, 10, 9, 7, 5, 3, 1, 0]
                ],
                'seed': [Rational(1,1), Rational(2,1), Rational(4,1)],
                'shape': {'reason': 'depends-on-the-point', 'value': None},
                'subgroup_node': 'n00',
                'uniform_shapes': ['regular polygon', 'prism', 'antiprism']
            },
            {
                'class_cycle_types': [[[1, 11]], [[11, 1]], [[11, 1]], [[11, 1]], [[11, 1]], [[11, 1]], [[1, 1], [2, 5]]],
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                'degree': 11,
                'fixed_dimension': 1,
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                    [1, 3, 0, 5, 2, 7, 4, 9, 6, 10, 8],
                    [2, 0, 4, 1, 6, 3, 8, 5, 10, 7, 9],
                    [3, 5, 1, 7, 0, 9, 2, 10, 4, 8, 6],
                    [4, 2, 6, 0, 8, 1, 10, 3, 9, 5, 7],
                    [5, 7, 3, 9, 1, 10, 0, 8, 2, 6, 4],
                    [6, 4, 8, 2, 10, 0, 9, 1, 7, 3, 5],
                    [7, 9, 5, 10, 3, 8, 1, 6, 0, 4, 2],
                    [8, 6, 10, 4, 9, 2, 7, 0, 5, 1, 3],
                    [9, 10, 7, 8, 5, 6, 3, 4, 1, 2, 0],
                    [10, 8, 9, 6, 7, 4, 5, 2, 3, 0, 1],
                    [0, 2, 1, 4, 3, 6, 5, 8, 7, 10, 9],
                    [1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 10],
                    [3, 1, 5, 0, 7, 2, 9, 4, 10, 6, 8],
                    [5, 3, 7, 1, 9, 0, 10, 2, 8, 4, 6],
                    [7, 5, 9, 3, 10, 1, 8, 0, 6, 2, 4],
                    [9, 7, 10, 5, 8, 3, 6, 1, 4, 0, 2],
                    [10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
                    [8, 10, 6, 9, 4, 7, 2, 5, 0, 3, 1],
                    [6, 8, 4, 10, 2, 9, 0, 7, 1, 5, 3],
                    [4, 6, 2, 8, 0, 10, 1, 9, 3, 7, 5],
                    [2, 4, 0, 6, 1, 8, 3, 10, 5, 9, 7]
                ],
                'seed': [Rational(1,1), Rational(0,1), Rational(0,1)],
                'shape': 'regular polygon',
                'subgroup_node': 'n01',
                'uniform_shapes': ['regular polygon']
            },
            {
                'class_cycle_types': [[[1, 2]], [[1, 2]], [[1, 2]], [[1, 2]], [[1, 2]], [[1, 2]], [[2, 1]]],
                'cosets': [0, 11],
                'degree': 2,
                'fixed_dimension': 1,
                'images': [
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0]
                ],
                'seed': [Rational(0,1), Rational(0,1), Rational(1,1)],
                'shape': 'segment',
                'subgroup_node': 'n02',
                'uniform_shapes': []
            },
            {
                'class_cycle_types': [[[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]]],
                'cosets': [0],
                'degree': 1,
                'fixed_dimension': 0,
                'images': [[0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0]],
                'seed': [Rational(0,1), Rational(0,1), Rational(0,1)],
                'shape': 'point',
                'subgroup_node': 'n03',
                'uniform_shapes': []
            }
        ],
        'figures': [
            {
                'class_cycle_types': [[[1, 22]], [[11, 2]], [[11, 2]], [[11, 2]], [[11, 2]], [[11, 2]], [[2, 11]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [
                    [0],
                    [1],
                    [2],
                    [3],
                    [4],
                    [5],
                    [6],
                    [7],
                    [8],
                    [9],
                    [10],
                    [11],
                    [12],
                    [13],
                    [14],
                    [15],
                    [16],
                    [17],
                    [18],
                    [19],
                    [20],
                    [21]
                ],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                'degree': 22,
                'figure': {
                    'kind': 'point',
                    'orbit': 0,
                    'vector': [Rational(1,1), Rational(2,1), Rational(4,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                    [1, 3, 0, 5, 2, 7, 4, 9, 6, 10, 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 11],
                    [2, 0, 4, 1, 6, 3, 8, 5, 10, 7, 9, 21, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
                    [3, 5, 1, 7, 0, 9, 2, 10, 4, 8, 6, 13, 14, 15, 16, 17, 18, 19, 20, 21, 11, 12],
                    [4, 2, 6, 0, 8, 1, 10, 3, 9, 5, 7, 20, 21, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    [5, 7, 3, 9, 1, 10, 0, 8, 2, 6, 4, 14, 15, 16, 17, 18, 19, 20, 21, 11, 12, 13],
                    [6, 4, 8, 2, 10, 0, 9, 1, 7, 3, 5, 19, 20, 21, 11, 12, 13, 14, 15, 16, 17, 18],
                    [7, 9, 5, 10, 3, 8, 1, 6, 0, 4, 2, 15, 16, 17, 18, 19, 20, 21, 11, 12, 13, 14],
                    [8, 6, 10, 4, 9, 2, 7, 0, 5, 1, 3, 18, 19, 20, 21, 11, 12, 13, 14, 15, 16, 17],
                    [9, 10, 7, 8, 5, 6, 3, 4, 1, 2, 0, 16, 17, 18, 19, 20, 21, 11, 12, 13, 14, 15],
                    [10, 8, 9, 6, 7, 4, 5, 2, 3, 0, 1, 17, 18, 19, 20, 21, 11, 12, 13, 14, 15, 16],
                    [11, 21, 12, 20, 13, 19, 14, 18, 15, 17, 16, 0, 2, 4, 6, 8, 10, 9, 7, 5, 3, 1],
                    [12, 11, 13, 21, 14, 20, 15, 19, 16, 18, 17, 1, 0, 2, 4, 6, 8, 10, 9, 7, 5, 3],
                    [13, 12, 14, 11, 15, 21, 16, 20, 17, 19, 18, 3, 1, 0, 2, 4, 6, 8, 10, 9, 7, 5],
                    [14, 13, 15, 12, 16, 11, 17, 21, 18, 20, 19, 5, 3, 1, 0, 2, 4, 6, 8, 10, 9, 7],
                    [15, 14, 16, 13, 17, 12, 18, 11, 19, 21, 20, 7, 5, 3, 1, 0, 2, 4, 6, 8, 10, 9],
                    [16, 15, 17, 14, 18, 13, 19, 12, 20, 11, 21, 9, 7, 5, 3, 1, 0, 2, 4, 6, 8, 10],
                    [17, 16, 18, 15, 19, 14, 20, 13, 21, 12, 11, 10, 9, 7, 5, 3, 1, 0, 2, 4, 6, 8],
                    [18, 17, 19, 16, 20, 15, 21, 14, 11, 13, 12, 8, 10, 9, 7, 5, 3, 1, 0, 2, 4, 6],
                    [19, 18, 20, 17, 21, 16, 11, 15, 12, 14, 13, 6, 8, 10, 9, 7, 5, 3, 1, 0, 2, 4],
                    [20, 19, 21, 18, 11, 17, 12, 16, 13, 15, 14, 4, 6, 8, 10, 9, 7, 5, 3, 1, 0, 2],
                    [21, 20, 11, 19, 12, 18, 13, 17, 14, 16, 15, 2, 4, 6, 8, 10, 9, 7, 5, 3, 1, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {
                        'copy': 1,
                        'cos': (Rational(9,14) + Rational(-5,42)*exp(2*pi*I*Rational(2,11)) + Rational(-5,42)*exp(2*pi*I*Rational(3,11)) + Rational(-5,42)*exp(2*pi*I*Rational(4,11)) + Rational(-5,42)*exp(2*pi*I*Rational(5,11)) + Rational(-5,42)*exp(2*pi*I*Rational(6,11)) + Rational(-5,42)*exp(2*pi*I*Rational(7,11)) + Rational(-5,42)*exp(2*pi*I*Rational(8,11)) + Rational(-5,42)*exp(2*pi*I*Rational(9,11))),
                        'size': 1
                    },
                    {
                        'copy': 2,
                        'cos': (Rational(9,14) + Rational(-5,42)*exp(2*pi*I*Rational(2,11)) + Rational(-5,42)*exp(2*pi*I*Rational(3,11)) + Rational(-5,42)*exp(2*pi*I*Rational(4,11)) + Rational(-5,42)*exp(2*pi*I*Rational(5,11)) + Rational(-5,42)*exp(2*pi*I*Rational(6,11)) + Rational(-5,42)*exp(2*pi*I*Rational(7,11)) + Rational(-5,42)*exp(2*pi*I*Rational(8,11)) + Rational(-5,42)*exp(2*pi*I*Rational(9,11))),
                        'size': 1
                    },
                    {
                        'copy': 3,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(2,11)) + Rational(5,42)*exp(2*pi*I*Rational(9,11))),
                        'size': 1
                    },
                    {
                        'copy': 4,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(2,11)) + Rational(5,42)*exp(2*pi*I*Rational(9,11))),
                        'size': 1
                    },
                    {
                        'copy': 5,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(3,11)) + Rational(5,42)*exp(2*pi*I*Rational(8,11))),
                        'size': 1
                    },
                    {
                        'copy': 6,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(3,11)) + Rational(5,42)*exp(2*pi*I*Rational(8,11))),
                        'size': 1
                    },
                    {
                        'copy': 7,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(4,11)) + Rational(5,42)*exp(2*pi*I*Rational(7,11))),
                        'size': 1
                    },
                    {
                        'copy': 8,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(4,11)) + Rational(5,42)*exp(2*pi*I*Rational(7,11))),
                        'size': 1
                    },
                    {
                        'copy': 9,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(5,11)) + Rational(5,42)*exp(2*pi*I*Rational(6,11))),
                        'size': 1
                    },
                    {
                        'copy': 10,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(5,11)) + Rational(5,42)*exp(2*pi*I*Rational(6,11))),
                        'size': 1
                    },
                    {'copy': 11, 'cos': Rational(-19,21), 'size': 1},
                    {
                        'copy': 12,
                        'cos': (Rational(-16,21) + Rational(-1,14)*exp(2*pi*I*Rational(4,44)) + Rational(2,21)*exp(2*pi*I*Rational(7,44)) + Rational(-2,21)*exp(2*pi*I*Rational(15,44)) + Rational(1,14)*exp(2*pi*I*Rational(18,44))),
                        'size': 1
                    },
                    {
                        'copy': 13,
                        'cos': (Rational(-16,21) + Rational(2,21)*exp(2*pi*I*Rational(3,44)) + Rational(-1,14)*exp(2*pi*I*Rational(8,44)) + Rational(1,14)*exp(2*pi*I*Rational(14,44)) + Rational(-2,21)*exp(2*pi*I*Rational(19,44))),
                        'size': 1
                    },
                    {
                        'copy': 14,
                        'cos': (Rational(-16,21) + Rational(4,21)*exp(2*pi*I*Rational(1,44)) + Rational(-2,21)*exp(2*pi*I*Rational(3,44)) + Rational(2,21)*exp(2*pi*I*Rational(5,44)) + Rational(-2,21)*exp(2*pi*I*Rational(7,44)) + Rational(2,21)*exp(2*pi*I*Rational(9,44)) + Rational(1,14)*exp(2*pi*I*Rational(10,44)) + Rational(-2,21)*exp(2*pi*I*Rational(11,44)) + Rational(-1,14)*exp(2*pi*I*Rational(12,44)) + Rational(2,21)*exp(2*pi*I*Rational(13,44)) + Rational(-2,21)*exp(2*pi*I*Rational(15,44)) + Rational(2,21)*exp(2*pi*I*Rational(17,44)) + Rational(-2,21)*exp(2*pi*I*Rational(19,44))),
                        'size': 1
                    },
                    {
                        'copy': 15,
                        'cos': (Rational(-16,21) + Rational(2,21)*exp(2*pi*I*Rational(5,44)) + Rational(1,14)*exp(2*pi*I*Rational(6,44)) + Rational(-1,14)*exp(2*pi*I*Rational(16,44)) + Rational(-2,21)*exp(2*pi*I*Rational(17,44))),
                        'size': 1
                    },
                    {
                        'copy': 16,
                        'cos': (Rational(-29,42) + Rational(1,14)*exp(2*pi*I*Rational(4,44)) + Rational(-1,14)*exp(2*pi*I*Rational(6,44)) + Rational(1,14)*exp(2*pi*I*Rational(8,44)) + Rational(2,21)*exp(2*pi*I*Rational(9,44)) + Rational(-1,14)*exp(2*pi*I*Rational(10,44)) + Rational(1,14)*exp(2*pi*I*Rational(12,44)) + Rational(-2,21)*exp(2*pi*I*Rational(13,44)) + Rational(-1,14)*exp(2*pi*I*Rational(14,44)) + Rational(1,14)*exp(2*pi*I*Rational(16,44)) + Rational(-1,14)*exp(2*pi*I*Rational(18,44))),
                        'size': 1
                    },
                    {
                        'copy': 17,
                        'cos': (Rational(-29,42) + Rational(1,14)*exp(2*pi*I*Rational(4,44)) + Rational(-1,14)*exp(2*pi*I*Rational(6,44)) + Rational(1,14)*exp(2*pi*I*Rational(8,44)) + Rational(-2,21)*exp(2*pi*I*Rational(9,44)) + Rational(-1,14)*exp(2*pi*I*Rational(10,44)) + Rational(1,14)*exp(2*pi*I*Rational(12,44)) + Rational(2,21)*exp(2*pi*I*Rational(13,44)) + Rational(-1,14)*exp(2*pi*I*Rational(14,44)) + Rational(1,14)*exp(2*pi*I*Rational(16,44)) + Rational(-1,14)*exp(2*pi*I*Rational(18,44))),
                        'size': 1
                    },
                    {
                        'copy': 18,
                        'cos': (Rational(-16,21) + Rational(-2,21)*exp(2*pi*I*Rational(5,44)) + Rational(1,14)*exp(2*pi*I*Rational(6,44)) + Rational(-1,14)*exp(2*pi*I*Rational(16,44)) + Rational(2,21)*exp(2*pi*I*Rational(17,44))),
                        'size': 1
                    },
                    {
                        'copy': 19,
                        'cos': (Rational(-16,21) + Rational(-4,21)*exp(2*pi*I*Rational(1,44)) + Rational(2,21)*exp(2*pi*I*Rational(3,44)) + Rational(-2,21)*exp(2*pi*I*Rational(5,44)) + Rational(2,21)*exp(2*pi*I*Rational(7,44)) + Rational(-2,21)*exp(2*pi*I*Rational(9,44)) + Rational(1,14)*exp(2*pi*I*Rational(10,44)) + Rational(2,21)*exp(2*pi*I*Rational(11,44)) + Rational(-1,14)*exp(2*pi*I*Rational(12,44)) + Rational(-2,21)*exp(2*pi*I*Rational(13,44)) + Rational(2,21)*exp(2*pi*I*Rational(15,44)) + Rational(-2,21)*exp(2*pi*I*Rational(17,44)) + Rational(2,21)*exp(2*pi*I*Rational(19,44))),
                        'size': 1
                    },
                    {
                        'copy': 20,
                        'cos': (Rational(-16,21) + Rational(-2,21)*exp(2*pi*I*Rational(3,44)) + Rational(-1,14)*exp(2*pi*I*Rational(8,44)) + Rational(1,14)*exp(2*pi*I*Rational(14,44)) + Rational(2,21)*exp(2*pi*I*Rational(19,44))),
                        'size': 1
                    },
                    {
                        'copy': 21,
                        'cos': (Rational(-16,21) + Rational(-1,14)*exp(2*pi*I*Rational(4,44)) + Rational(-2,21)*exp(2*pi*I*Rational(7,44)) + Rational(2,21)*exp(2*pi*I*Rational(15,44)) + Rational(1,14)*exp(2*pi*I*Rational(18,44))),
                        'size': 1
                    }
                ],
                'rank': 22,
                'site_node': 'n00',
                'subgroup_node': 'n00',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [
                    [Rational(1,1), Rational(2,1), Rational(4,1)],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(4,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(18,44))),
                        (Rational(1,1)*exp(2*pi*I*Rational(4,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(18,44))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(4,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(18,44))),
                        (Rational(1,1)*exp(2*pi*I*Rational(4,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(18,44))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(8,44)) + Rational(-1,2)*exp(2*pi*I*Rational(14,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(8,44)) + Rational(-1,1)*exp(2*pi*I*Rational(14,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(8,44)) + Rational(-1,2)*exp(2*pi*I*Rational(14,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(8,44)) + Rational(-1,1)*exp(2*pi*I*Rational(14,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(10,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(12,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(10,44)) + Rational(-1,2)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(12,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(10,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(12,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(10,44)) + Rational(1,2)*exp(2*pi*I*Rational(11,44)) + Rational(1,1)*exp(2*pi*I*Rational(12,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(6,44)) + Rational(1,2)*exp(2*pi*I*Rational(16,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(6,44)) + Rational(1,1)*exp(2*pi*I*Rational(16,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(6,44)) + Rational(1,2)*exp(2*pi*I*Rational(16,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(6,44)) + Rational(1,1)*exp(2*pi*I*Rational(16,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(4,44)) + Rational(1,2)*exp(2*pi*I*Rational(6,44)) + Rational(-1,2)*exp(2*pi*I*Rational(8,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(10,44)) + Rational(-1,2)*exp(2*pi*I*Rational(12,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(14,44)) + Rational(-1,2)*exp(2*pi*I*Rational(16,44)) + Rational(1,2)*exp(2*pi*I*Rational(18,44))),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,44)) + Rational(1,1)*exp(2*pi*I*Rational(6,44)) + Rational(-1,1)*exp(2*pi*I*Rational(8,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(10,44)) + Rational(-1,1)*exp(2*pi*I*Rational(12,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(14,44)) + Rational(-1,1)*exp(2*pi*I*Rational(16,44)) + Rational(1,1)*exp(2*pi*I*Rational(18,44))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(4,44)) + Rational(1,2)*exp(2*pi*I*Rational(6,44)) + Rational(-1,2)*exp(2*pi*I*Rational(8,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(10,44)) + Rational(-1,2)*exp(2*pi*I*Rational(12,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(14,44)) + Rational(-1,2)*exp(2*pi*I*Rational(16,44)) + Rational(1,2)*exp(2*pi*I*Rational(18,44))),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,44)) + Rational(1,1)*exp(2*pi*I*Rational(6,44)) + Rational(-1,1)*exp(2*pi*I*Rational(8,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(10,44)) + Rational(-1,1)*exp(2*pi*I*Rational(12,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(14,44)) + Rational(-1,1)*exp(2*pi*I*Rational(16,44)) + Rational(1,1)*exp(2*pi*I*Rational(18,44))),
                        Rational(4,1)
                    ],
                    [Rational(1,1), Rational(-2,1), Rational(-4,1)],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(4,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(18,44))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(4,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(18,44))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(8,44)) + Rational(-1,2)*exp(2*pi*I*Rational(14,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(8,44)) + Rational(1,1)*exp(2*pi*I*Rational(14,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(2,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(10,44)) + Rational(-1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(12,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44)) + Rational(-1,1)*exp(2*pi*I*Rational(19,44))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(10,44)) + Rational(-1,2)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(12,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(6,44)) + Rational(1,2)*exp(2*pi*I*Rational(16,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(6,44)) + Rational(-1,1)*exp(2*pi*I*Rational(16,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(4,44)) + Rational(1,2)*exp(2*pi*I*Rational(6,44)) + Rational(-1,2)*exp(2*pi*I*Rational(8,44)) + Rational(1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(10,44)) + Rational(-1,2)*exp(2*pi*I*Rational(12,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(14,44)) + Rational(-1,2)*exp(2*pi*I*Rational(16,44)) + Rational(1,2)*exp(2*pi*I*Rational(18,44))),
                        (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,44)) + Rational(-1,1)*exp(2*pi*I*Rational(6,44)) + Rational(1,1)*exp(2*pi*I*Rational(8,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(10,44)) + Rational(1,1)*exp(2*pi*I*Rational(12,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(14,44)) + Rational(1,1)*exp(2*pi*I*Rational(16,44)) + Rational(-1,1)*exp(2*pi*I*Rational(18,44))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(4,44)) + Rational(1,2)*exp(2*pi*I*Rational(6,44)) + Rational(-1,2)*exp(2*pi*I*Rational(8,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(10,44)) + Rational(-1,2)*exp(2*pi*I*Rational(12,44)) + Rational(1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(14,44)) + Rational(-1,2)*exp(2*pi*I*Rational(16,44)) + Rational(1,2)*exp(2*pi*I*Rational(18,44))),
                        (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(4,44)) + Rational(-1,1)*exp(2*pi*I*Rational(6,44)) + Rational(1,1)*exp(2*pi*I*Rational(8,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,1)*exp(2*pi*I*Rational(10,44)) + Rational(1,1)*exp(2*pi*I*Rational(12,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,1)*exp(2*pi*I*Rational(14,44)) + Rational(1,1)*exp(2*pi*I*Rational(16,44)) + Rational(-1,1)*exp(2*pi*I*Rational(18,44))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(6,44)) + Rational(1,2)*exp(2*pi*I*Rational(16,44)) + Rational(1,1)*exp(2*pi*I*Rational(17,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(6,44)) + Rational(-1,1)*exp(2*pi*I*Rational(16,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(-2,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,1)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(5,44)) + Rational(1,1)*exp(2*pi*I*Rational(7,44)) + Rational(-1,1)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(10,44)) + Rational(1,1)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(12,44)) + Rational(-1,1)*exp(2*pi*I*Rational(13,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,1)*exp(2*pi*I*Rational(17,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,1)*exp(2*pi*I*Rational(10,44)) + Rational(1,2)*exp(2*pi*I*Rational(11,44)) + Rational(-1,1)*exp(2*pi*I*Rational(12,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(8,44)) + Rational(-1,2)*exp(2*pi*I*Rational(14,44)) + Rational(1,1)*exp(2*pi*I*Rational(19,44))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,1)*exp(2*pi*I*Rational(8,44)) + Rational(1,1)*exp(2*pi*I*Rational(14,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(4,44)) + Rational(-1,1)*exp(2*pi*I*Rational(7,44)) + Rational(1,1)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(18,44))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(4,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,1)*exp(2*pi*I*Rational(18,44))),
                        Rational(-4,1)
                    ]
                ]
            },
            {
                'class_cycle_types': [[[1, 11]], [[11, 1]], [[11, 1]], [[11, 1]], [[11, 1]], [[11, 1]], [[1, 1], [2, 5]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3], [4], [5], [6], [7], [8], [9], [10]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                'degree': 11,
                'figure': {
                    'kind': 'point',
                    'orbit': 1,
                    'vector': [Rational(1,1), Rational(0,1), Rational(0,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                    [1, 3, 0, 5, 2, 7, 4, 9, 6, 10, 8],
                    [2, 0, 4, 1, 6, 3, 8, 5, 10, 7, 9],
                    [3, 5, 1, 7, 0, 9, 2, 10, 4, 8, 6],
                    [4, 2, 6, 0, 8, 1, 10, 3, 9, 5, 7],
                    [5, 7, 3, 9, 1, 10, 0, 8, 2, 6, 4],
                    [6, 4, 8, 2, 10, 0, 9, 1, 7, 3, 5],
                    [7, 9, 5, 10, 3, 8, 1, 6, 0, 4, 2],
                    [8, 6, 10, 4, 9, 2, 7, 0, 5, 1, 3],
                    [9, 10, 7, 8, 5, 6, 3, 4, 1, 2, 0],
                    [10, 8, 9, 6, 7, 4, 5, 2, 3, 0, 1],
                    [0, 2, 1, 4, 3, 6, 5, 8, 7, 10, 9],
                    [1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 10],
                    [3, 1, 5, 0, 7, 2, 9, 4, 10, 6, 8],
                    [5, 3, 7, 1, 9, 0, 10, 2, 8, 4, 6],
                    [7, 5, 9, 3, 10, 1, 8, 0, 6, 2, 4],
                    [9, 7, 10, 5, 8, 3, 6, 1, 4, 0, 2],
                    [10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
                    [8, 10, 6, 9, 4, 7, 2, 5, 0, 3, 1],
                    [6, 8, 4, 10, 2, 9, 0, 7, 1, 5, 3],
                    [4, 6, 2, 8, 0, 10, 1, 9, 3, 7, 5],
                    [2, 4, 0, 6, 1, 8, 3, 10, 5, 9, 7]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {
                        'copy': 1,
                        'cos': (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        'size': 2
                    },
                    {
                        'copy': 3,
                        'cos': (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        'size': 2
                    },
                    {
                        'copy': 5,
                        'cos': (Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11))),
                        'size': 2
                    },
                    {
                        'copy': 7,
                        'cos': (Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11))),
                        'size': 2
                    },
                    {
                        'copy': 9,
                        'cos': (Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11))),
                        'size': 2
                    }
                ],
                'rank': 6,
                'site_node': 'n01',
                'subgroup_node': 'n01',
                'vertex_shape': 'regular polygon',
                'vertices': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,11)) + Rational(1,2)*exp(2*pi*I*Rational(8,11))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(11,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(4,11)) + Rational(1,2)*exp(2*pi*I*Rational(7,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11))),
                        (Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(5,11)) + Rational(1,2)*exp(2*pi*I*Rational(6,11))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44))),
                        Rational(0,1)
                    ]
                ]
            },
            {
                'class_cycle_types': [[[1, 2]], [[1, 2]], [[1, 2]], [[1, 2]], [[1, 2]], [[1, 2]], [[2, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1]],
                'copies_per_vertex': 1,
                'cosets': [0, 11],
                'degree': 2,
                'figure': {
                    'kind': 'point',
                    'orbit': 2,
                    'vector': [Rational(0,1), Rational(0,1), Rational(1,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [0, 1],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(-1,1), 'size': 1}
                ],
                'rank': 2,
                'site_node': 'n02',
                'subgroup_node': 'n02',
                'vertex_shape': 'segment',
                'vertices': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0]],
                'copies_per_vertex': 1,
                'cosets': [0],
                'degree': 1,
                'figure': {
                    'kind': 'point',
                    'orbit': 3,
                    'vector': [Rational(0,1), Rational(0,1), Rational(0,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [[0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0]],
                'pair_classes': [{'copy': 0, 'size': 1}],
                'rank': 1,
                'site_node': 'n03',
                'subgroup_node': 'n03',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [[Rational(0,1), Rational(0,1), Rational(0,1)]]
            }
        ],
        'marks': {
            'columns': ['n00', 'n01', 'n02', 'n03'],
            'rows': [[22, 0, 0, 0], [11, 1, 0, 0], [2, 0, 2, 0], [1, 1, 1, 1]]
        }
    },
    'schema': 'point-group-atlas/group/1',
    'subduction_basis': {
        'allowed_m': {
            'modulus': 11,
            'residues': [
                {'even': [0], 'irrep': 'A_1', 'irrep_id': 'A1', 'odd': [0]},
                {'even': [0], 'irrep': 'A_2', 'irrep_id': 'A2', 'odd': [0]},
                {'even': [1, 10], 'irrep': 'E_1', 'irrep_id': 'E1', 'odd': [1, 10]},
                {'even': [2, 9], 'irrep': 'E_2', 'irrep_id': 'E2', 'odd': [2, 9]},
                {'even': [3, 8], 'irrep': 'E_3', 'irrep_id': 'E3', 'odd': [3, 8]},
                {'even': [4, 7], 'irrep': 'E_4', 'irrep_id': 'E4', 'odd': [4, 7]},
                {'even': [5, 6], 'irrep': 'E_5', 'irrep_id': 'E5', 'odd': [5, 6]}
            ]
        },
        'closed_form': {
            'abelian_index': 2,
            'abelian_part': 'C_N',
            'cases': [
                {
                    'case': 'chi_m != chi_-m, G abelian',
                    'dim': 1,
                    'kind': 'single_ket',
                    'vectors': '|J,m> for the first irrep of a complex pair, (-1)^m |J,m> for its partner (CONVENTIONS.md section 14.1)'
                },
                {
                    'case': 'chi_m != chi_-m, G not abelian',
                    'dim': 2,
                    'kind': 'partner_pair',
                    'vectors': 'mu = 1: |J,m_1>; mu = 2: c |J,-m_1>, c = +1 or -1, both times i when c != (-1)^m_1 (CONVENTIONS.md section 14.1)'
                },
                {
                    'case': 'chi_m = chi_-m, m > 0',
                    'dim': 1,
                    'kind': 'pm_pair',
                    'vectors': '|J,m> + s |J,-m>, s = +1 and s = -1, times i when s != (-1)^m'
                },
                {'case': 'm = 0', 'dim': 1, 'kind': 'single_ket', 'vectors': '|J,0>'}
            ],
            'flip': 'C_2x',
            'multiplicity': [
                {'even': 'floor(J/11) + 1', 'irrep': 'A_1', 'irrep_id': 'A1', 'odd': 'floor(J/11)'},
                {'even': 'floor(J/11)', 'irrep': 'A_2', 'irrep_id': 'A2', 'odd': 'floor(J/11) + 1'},
                {'even': 'n_11(J,1)', 'irrep': 'E_1', 'irrep_id': 'E1', 'odd': 'n_11(J,1)'},
                {'even': 'n_11(J,2)', 'irrep': 'E_2', 'irrep_id': 'E2', 'odd': 'n_11(J,2)'},
                {'even': 'n_11(J,3)', 'irrep': 'E_3', 'irrep_id': 'E3', 'odd': 'n_11(J,3)'},
                {'even': 'n_11(J,4)', 'irrep': 'E_4', 'irrep_id': 'E4', 'odd': 'n_11(J,4)'},
                {'even': 'n_11(J,5)', 'irrep': 'E_5', 'irrep_id': 'E5', 'odd': 'n_11(J,5)'}
            ],
            'parity_label_map': {
                'A_1': 'A_1',
                'A_2': 'A_2',
                'E_1': 'E_1',
                'E_2': 'E_2',
                'E_3': 'E_3',
                'E_4': 'E_4',
                'E_5': 'E_5'
            },
            'parity_rule': 'D^(J,-(-1)^J)|G = (D^(J,(-1)^J)|G) (x) det_G: at the other parity a block keeps its kets and its label is multiplied by det_G (parity_label_map); inside a 2-D block the partner order, the sign of mu = 2 and the factor i are set by rule 4 at that parity (CONVENTIONS.md section 14.1)',
            'self_conjugacy_condition': '2m = 0 (mod N)',
            'structure_theorem': 'A = G n C_infh acts diagonally on |J,m>; either G = A (abelian) or [G:A] = 2 with the coset generated by one flip (the field flip, C_2x or sigma_v(xz)) sending m -> -m'
        },
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 66,
            'blocks': [
                {
                    'J': 0,
                    'dim': 1,
                    'irrep': 'A_1',
                    'irrep_id': 'A1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'dim': 1,
                    'irrep': 'A_2',
                    'irrep_id': 'A2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 2}
                    ]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': 'A_1',
                    'irrep_id': 'A1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': 'A_2',
                    'irrep_id': 'A2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 2}
                    ]
                },
                {
                    'J': 3,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 3,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 3}], 'mu': 2}
                    ]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': 'A_1',
                    'irrep_id': 'A1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 4,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 2}
                    ]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': 'A_2',
                    'irrep_id': 'A2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 2}
                    ]
                },
                {
                    'J': 5,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 3}], 'mu': 2}
                    ]
                },
                {
                    'J': 5,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 2}
                    ]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': 'A_1',
                    'irrep_id': 'A1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 6,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 2}
                    ]
                },
                {
                    'J': 6,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 6,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 2}
                    ]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': 'A_2',
                    'irrep_id': 'A2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 2}
                    ]
                },
                {
                    'J': 7,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 3}], 'mu': 2}
                    ]
                },
                {
                    'J': 7,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -7}], 'mu': 2}
                    ]
                },
                {
                    'J': 7,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 2}
                    ]
                },
                {
                    'J': 7,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 6,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': 'A_1',
                    'irrep_id': 'A1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 8,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 2}
                    ]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 2}
                    ]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 6,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'A_2',
                    'irrep_id': 'A2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 2,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -9}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 3}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 8,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 8}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -8}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 4,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': -7}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 6,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'A_1',
                    'irrep_id': 'A1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'seed_sign': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 1,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -1}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 1}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_1',
                    'irrep_id': 'E1',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 10,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 10}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -10}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 2,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_2',
                    'irrep_id': 'E2',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 3,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -3}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 3}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_3',
                    'irrep_id': 'E3',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 8,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 4,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_4',
                    'irrep_id': 'E4',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 5,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -5}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 5}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_5',
                    'irrep_id': 'E5',
                    'kappa': 2,
                    'kind': 'partner_pair',
                    'seed_m': 6,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 2}
                    ]
                }
            ],
            'vector_count': 121
        },
        'generating_function': {
            'denominator': [2, 11],
            'numerators': [
                {
                    'coefficients': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': 'A_1',
                    'irrep_id': 'A1'
                },
                {
                    'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    'irrep': 'A_2',
                    'irrep_id': 'A2'
                },
                {
                    'coefficients': [0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1],
                    'irrep': 'E_1',
                    'irrep_id': 'E1'
                },
                {
                    'coefficients': [0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1],
                    'irrep': 'E_2',
                    'irrep_id': 'E2'
                },
                {'coefficients': [0, 0, 0, 1, 1, 0, 0, 0, 1, 1], 'irrep': 'E_3', 'irrep_id': 'E3'},
                {'coefficients': [0, 0, 0, 0, 1, 1, 0, 1, 1], 'irrep': 'E_4', 'irrep_id': 'E4'},
                {'coefficients': [0, 0, 0, 0, 0, 1, 2, 1], 'irrep': 'E_5', 'irrep_id': 'E5'}
            ]
        },
        'status': 'closed-form'
    },
    'subduction_embeddings': {
        'alternative_table_count': 0,
        'count': 4,
        'embeddings': [
            {
                'class_size': 1,
                'elements': [0],
                'id': 'n00',
                'monomorphism': {'count': 1, 'determined': True, 'distinct_subductions': 1, 'map': [0], 'setting': []},
                'normal': True,
                'normalizer_order': 22,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A1',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1',
                        'terms': [{'irrep': 'A', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E2',
                        'terms': [{'irrep': 'A', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3',
                        'terms': [{'irrep': 'A', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E4',
                        'terms': [{'irrep': 'A', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5',
                        'terms': [{'irrep': 'A', 'multiplicity': 2}]
                    }
                ],
                'subgroup': {'index': 22, 'o3_class': 'C1', 'order': 1, 'schoenflies': 'C_1'},
                'transversal': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
            },
            {
                'class_size': 11,
                'elements': [0, 11],
                'id': 'n01',
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 11],
                    'setting': [
                        {'g_class': 'C2', 'g_index': 11, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer_order': 2,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A1',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'B',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A2',
                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'B',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'B',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'B',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'B',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E4',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'B',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 11, 'o3_class': 'C2', 'order': 2, 'schoenflies': 'C_2'},
                'transversal': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
            },
            {
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                'id': 'n02',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 3, 5, 7, 9, 10, 8, 6, 4, 2],
                    'setting': [
                        {'g_class': 'C11', 'g_index': 1, 'g_symbol': 'C_11', 'h_index': 1, 'h_symbol': 'C_11'}
                    ]
                },
                'normal': True,
                'normalizer_order': 22,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A1',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1',
                        'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E2',
                        'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3',
                        'terms': [{'irrep': '1E3', 'multiplicity': 1}, {'irrep': '2E3', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E4',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E4',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E4',
                        'terms': [{'irrep': '1E4', 'multiplicity': 1}, {'irrep': '2E4', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E5',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E5',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5',
                        'terms': [{'irrep': '1E5', 'multiplicity': 1}, {'irrep': '2E5', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 2, 'o3_class': 'C11', 'order': 11, 'schoenflies': 'C_11'},
                'transversal': [0, 11]
            },
            {
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                'id': 'n03',
                'monomorphism': {
                    'count': 22,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                    'setting': [
                        {'g_class': 'C11', 'g_index': 1, 'g_symbol': 'C_11', 'h_index': 1, 'h_symbol': 'C_11'},
                        {'g_class': 'C2', 'g_index': 11, 'g_symbol': 'C_2', 'h_index': 11, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': True,
                'normalizer_order': 22,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A1',
                        'terms': [{'irrep': 'A1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E1',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E1',
                        'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E2',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E2',
                        'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E3',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E3',
                        'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E4',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E4',
                        'terms': [{'irrep': 'E4', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'E5',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E5',
                        'terms': [{'irrep': 'E5', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 1, 'o3_class': 'D11', 'order': 22, 'schoenflies': 'D_11'},
                'transversal': [0]
            }
        ],
        'embeddings_with_alternative_settings': 0
    },
    'subduction_o3': {
        'J_max_tabulated': 20,
        'domain': 'integer J',
        'embedding': {'id': 'D_11/standard'},
        'parities': {
            'g': {
                'increment': {'A1': 2, 'A2': 2, 'E1': 4, 'E2': 4, 'E3': 4, 'E4': 4, 'E5': 4},
                'residues': [
                    {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 0, 'E5': 0},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 2},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 0, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 3},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 4},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 4, 'E5': 4},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 4, 'E4': 4, 'E5': 4},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 4, 'E3': 4, 'E4': 4, 'E5': 4},
                    {'A1': 1, 'A2': 2, 'E1': 4, 'E2': 4, 'E3': 4, 'E4': 4, 'E5': 4}
                ],
                'table': [
                    {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 0, 'E5': 0},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 2},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 0, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 3},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 4},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 4, 'E5': 4},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 4, 'E4': 4, 'E5': 4},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 4, 'E3': 4, 'E4': 4, 'E5': 4}
                ]
            },
            'u': {
                'increment': {'A1': 2, 'A2': 2, 'E1': 4, 'E2': 4, 'E3': 4, 'E4': 4, 'E5': 4},
                'residues': [
                    {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 0, 'E5': 0},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 2},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 0, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 3},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 4},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 4, 'E5': 4},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 4, 'E4': 4, 'E5': 4},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 4, 'E3': 4, 'E4': 4, 'E5': 4},
                    {'A1': 1, 'A2': 2, 'E1': 4, 'E2': 4, 'E3': 4, 'E4': 4, 'E5': 4}
                ],
                'table': [
                    {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 0, 'E5': 0},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 0},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 2},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 0, 'A2': 1, 'E1': 1, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 0, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 2, 'E4': 2, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 2, 'E5': 2},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 2},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 3},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 3, 'E5': 4},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 3, 'E3': 3, 'E4': 4, 'E5': 4},
                    {'A1': 1, 'A2': 2, 'E1': 3, 'E2': 3, 'E3': 4, 'E4': 4, 'E5': 4},
                    {'A1': 2, 'A2': 1, 'E1': 3, 'E2': 4, 'E3': 4, 'E4': 4, 'E5': 4}
                ]
            }
        },
        'period': 22
    },
    'subduction_unitary': {
        'levels': [
            {
                'bases_location': 'data/subduction_unitary/D11/E1.json.gz',
                'chain': {
                    'image': 'C_11v',
                    'kind': 'U(2) > O(2) > image',
                    'rule': 'Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image'
                },
                'dim': 2,
                'irrep': 'E_1',
                'irrep_id': 'E1',
                'partner_functions': ['x-iy', 'x+iy'],
                'symmetric': {
                    'bases': {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 0,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [0, 0]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 1,
                                'v': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 2,
                                'v': 2,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 2]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 2,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [1, 1]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 1,
                                'v': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 2]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 4]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 2,
                                'v': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 4,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [2, 2]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 5]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 4]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 1,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 6]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [6, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 5]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 2,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 4]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 6,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [3, 3]}], 'mu': 1}]
                            }
                        ],
                        'v_max': 6
                    },
                    'generating_function': {
                        'denominator': [2, 11],
                        'numerators': [
                            {'coefficients': [1], 'irrep': 'A_1', 'irrep_id': 'A1'},
                            {
                                'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                'irrep': 'A_2',
                                'irrep_id': 'A2'
                            },
                            {
                                'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                'irrep': 'E_1',
                                'irrep_id': 'E1'
                            },
                            {'coefficients': [0, 0, 1, 0, 0, 0, 0, 0, 0, 1], 'irrep': 'E_2', 'irrep_id': 'E2'},
                            {'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 1], 'irrep': 'E_3', 'irrep_id': 'E3'},
                            {'coefficients': [0, 0, 0, 0, 1, 0, 0, 1], 'irrep': 'E_4', 'irrep_id': 'E4'},
                            {'coefficients': [0, 0, 0, 0, 0, 1, 1], 'irrep': 'E_5', 'irrep_id': 'E5'}
                        ]
                    },
                    'harmonic': {
                        'l_max_tabulated': 12,
                        'table': [
                            {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 1, 'A2': 1, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0}
                        ]
                    },
                    'increment': {'A1': 1, 'A2': 1, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    'period': 22,
                    'table': [
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 1, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 1, 'E5': 1},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 2, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1}
                    ],
                    'v_max_tabulated': 12
                },
                'two_column': [
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [{'components': [{'determinant': [], 'e': Rational(1,1)}], 'mu': 1}]
                            }
                        ],
                        'dim': 1,
                        'n': 0,
                        'partition': [],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[1, 1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[2, 1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            }
                        ],
                        'dim': 2,
                        'n': 1,
                        'partition': [1],
                        'table': {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[1, 1], [1, -1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[2, 1], [2, -1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 2,
                        'partition': [2],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1]], 'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 2,
                        'partition': [1, 1],
                        'table': {'A1': 0, 'A2': 1, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'determinant': [[1, 1], [2, 1], [2, -1]], 'e': Rational(1,1)}],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'dim': 2,
                        'n': 3,
                        'partition': [2, 1],
                        'table': {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 4,
                        'partition': [2, 2],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    }
                ]
            },
            {
                'bases_location': 'data/subduction_unitary/D11/E2.json.gz',
                'chain': {
                    'image': 'C_11v',
                    'kind': 'U(2) > O(2) > image',
                    'rule': 'Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image'
                },
                'dim': 2,
                'irrep': 'E_2',
                'irrep_id': 'E2',
                'partner_functions': ['(x-iy)^2', '(x+iy)^2'],
                'symmetric': {
                    'bases': {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 0,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [0, 0]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 1,
                                'v': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 2,
                                'v': 2,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 2]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 2,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [1, 1]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 3]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 1,
                                'v': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 2]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 4]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 2,
                                'v': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 4,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [2, 2]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 5]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 4]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 1,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [6, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 6]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 5]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 2,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 4]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 6,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [3, 3]}], 'mu': 1}]
                            }
                        ],
                        'v_max': 6
                    },
                    'generating_function': {
                        'denominator': [2, 11],
                        'numerators': [
                            {'coefficients': [1], 'irrep': 'A_1', 'irrep_id': 'A1'},
                            {
                                'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                'irrep': 'A_2',
                                'irrep_id': 'A2'
                            },
                            {'coefficients': [0, 0, 0, 0, 0, 1, 1], 'irrep': 'E_1', 'irrep_id': 'E1'},
                            {
                                'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                'irrep': 'E_2',
                                'irrep_id': 'E2'
                            },
                            {'coefficients': [0, 0, 0, 0, 1, 0, 0, 1], 'irrep': 'E_3', 'irrep_id': 'E3'},
                            {'coefficients': [0, 0, 1, 0, 0, 0, 0, 0, 0, 1], 'irrep': 'E_4', 'irrep_id': 'E4'},
                            {'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 1], 'irrep': 'E_5', 'irrep_id': 'E5'}
                        ]
                    },
                    'harmonic': {
                        'l_max_tabulated': 12,
                        'table': [
                            {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 1, 'A2': 1, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0}
                        ]
                    },
                    'increment': {'A1': 1, 'A2': 1, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    'period': 22,
                    'table': [
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 1, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 1, 'E4': 1, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 0, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 2, 'E3': 1, 'E4': 1, 'E5': 1}
                    ],
                    'v_max_tabulated': 12
                },
                'two_column': [
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [{'components': [{'determinant': [], 'e': Rational(1,1)}], 'mu': 1}]
                            }
                        ],
                        'dim': 1,
                        'n': 0,
                        'partition': [],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[1, 1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[2, 1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            }
                        ],
                        'dim': 2,
                        'n': 1,
                        'partition': [1],
                        'table': {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[1, 1], [1, -1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[2, 1], [2, -1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 2,
                        'partition': [2],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1]], 'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 2,
                        'partition': [1, 1],
                        'table': {'A1': 0, 'A2': 1, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'determinant': [[1, 1], [2, 1], [2, -1]], 'e': Rational(1,1)}],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'dim': 2,
                        'n': 3,
                        'partition': [2, 1],
                        'table': {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 4,
                        'partition': [2, 2],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    }
                ]
            },
            {
                'bases_location': 'data/subduction_unitary/D11/E3.json.gz',
                'chain': {
                    'image': 'C_11v',
                    'kind': 'U(2) > O(2) > image',
                    'rule': 'Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image'
                },
                'dim': 2,
                'irrep': 'E_3',
                'irrep_id': 'E3',
                'partner_functions': ['(x-iy)^3', '(x+iy)^3'],
                'symmetric': {
                    'bases': {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 0,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [0, 0]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 1,
                                'v': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 2,
                                'v': 2,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 2,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [1, 1]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 3]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 1,
                                'v': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 2]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 4]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 2,
                                'v': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 3]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 4,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [2, 2]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 5]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 4]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 1,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 6]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [6, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 5]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 2,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 4]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 2]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 6,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [3, 3]}], 'mu': 1}]
                            }
                        ],
                        'v_max': 6
                    },
                    'generating_function': {
                        'denominator': [2, 11],
                        'numerators': [
                            {'coefficients': [1], 'irrep': 'A_1', 'irrep_id': 'A1'},
                            {
                                'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                'irrep': 'A_2',
                                'irrep_id': 'A2'
                            },
                            {'coefficients': [0, 0, 0, 0, 1, 0, 0, 1], 'irrep': 'E_1', 'irrep_id': 'E1'},
                            {'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 1], 'irrep': 'E_2', 'irrep_id': 'E2'},
                            {
                                'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                'irrep': 'E_3',
                                'irrep_id': 'E3'
                            },
                            {'coefficients': [0, 0, 0, 0, 0, 1, 1], 'irrep': 'E_4', 'irrep_id': 'E4'},
                            {'coefficients': [0, 0, 1, 0, 0, 0, 0, 0, 0, 1], 'irrep': 'E_5', 'irrep_id': 'E5'}
                        ]
                    },
                    'harmonic': {
                        'l_max_tabulated': 12,
                        'table': [
                            {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                            {'A1': 1, 'A2': 1, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0}
                        ]
                    },
                    'increment': {'A1': 1, 'A2': 1, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    'period': 22,
                    'table': [
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                        {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 1, 'E4': 0, 'E5': 0},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                        {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 0},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 1},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 0},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 1, 'E5': 1},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 2, 'E4': 1, 'E5': 1}
                    ],
                    'v_max_tabulated': 12
                },
                'two_column': [
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [{'components': [{'determinant': [], 'e': Rational(1,1)}], 'mu': 1}]
                            }
                        ],
                        'dim': 1,
                        'n': 0,
                        'partition': [],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[1, 1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[2, 1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            }
                        ],
                        'dim': 2,
                        'n': 1,
                        'partition': [1],
                        'table': {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[2, 1], [2, -1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[1, 1], [1, -1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 2,
                        'partition': [2],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1]], 'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 2,
                        'partition': [1, 1],
                        'table': {'A1': 0, 'A2': 1, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'determinant': [[1, 1], [2, 1], [2, -1]], 'e': Rational(1,1)}],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'dim': 2,
                        'n': 3,
                        'partition': [2, 1],
                        'table': {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 4,
                        'partition': [2, 2],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    }
                ]
            },
            {
                'bases_location': 'data/subduction_unitary/D11/E4.json.gz',
                'chain': {
                    'image': 'C_11v',
                    'kind': 'U(2) > O(2) > image',
                    'rule': 'Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image'
                },
                'dim': 2,
                'irrep': 'E_4',
                'irrep_id': 'E4',
                'partner_functions': ['(x-iy)^4', '(x+iy)^4'],
                'symmetric': {
                    'bases': {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 0,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [0, 0]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 1,
                                'v': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 2,
                                'v': 2,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 2,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [1, 1]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 1,
                                'v': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 2]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 4]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 2,
                                'v': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 3]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 4,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [2, 2]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 5]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 4]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 1,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [6, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 6]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 5]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 2,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 4]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 2]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 6,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [3, 3]}], 'mu': 1}]
                            }
                        ],
                        'v_max': 6
                    },
                    'generating_function': {
                        'denominator': [2, 11],
                        'numerators': [
                            {'coefficients': [1], 'irrep': 'A_1', 'irrep_id': 'A1'},
                            {
                                'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                'irrep': 'A_2',
                                'irrep_id': 'A2'
                            },
                            {'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 1], 'irrep': 'E_1', 'irrep_id': 'E1'},
                            {'coefficients': [0, 0, 0, 0, 0, 1, 1], 'irrep': 'E_2', 'irrep_id': 'E2'},
                            {'coefficients': [0, 0, 1, 0, 0, 0, 0, 0, 0, 1], 'irrep': 'E_3', 'irrep_id': 'E3'},
                            {
                                'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                'irrep': 'E_4',
                                'irrep_id': 'E4'
                            },
                            {'coefficients': [0, 0, 0, 0, 1, 0, 0, 1], 'irrep': 'E_5', 'irrep_id': 'E5'}
                        ]
                    },
                    'harmonic': {
                        'l_max_tabulated': 12,
                        'table': [
                            {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                            {'A1': 1, 'A2': 1, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0}
                        ]
                    },
                    'increment': {'A1': 1, 'A2': 1, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    'period': 22,
                    'table': [
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 1},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 1, 'E5': 0},
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 1, 'E4': 0, 'E5': 1},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 0, 'E5': 1},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 2, 'E5': 1}
                    ],
                    'v_max_tabulated': 12
                },
                'two_column': [
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [{'components': [{'determinant': [], 'e': Rational(1,1)}], 'mu': 1}]
                            }
                        ],
                        'dim': 1,
                        'n': 0,
                        'partition': [],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[1, 1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[2, 1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            }
                        ],
                        'dim': 2,
                        'n': 1,
                        'partition': [1],
                        'table': {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[2, 1], [2, -1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[1, 1], [1, -1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 2,
                        'partition': [2],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1]], 'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 2,
                        'partition': [1, 1],
                        'table': {'A1': 0, 'A2': 1, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'determinant': [[1, 1], [2, 1], [2, -1]], 'e': Rational(1,1)}],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'dim': 2,
                        'n': 3,
                        'partition': [2, 1],
                        'table': {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 4,
                        'partition': [2, 2],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    }
                ]
            },
            {
                'bases_location': 'data/subduction_unitary/D11/E5.json.gz',
                'chain': {
                    'image': 'C_11v',
                    'kind': 'U(2) > O(2) > image',
                    'rule': 'Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image'
                },
                'dim': 2,
                'irrep': 'E_5',
                'irrep_id': 'E5',
                'partner_functions': ['(x-iy)^5', '(x+iy)^5'],
                'symmetric': {
                    'bases': {
                        'blocks': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 0,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [0, 0]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 1,
                                'v': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 2,
                                'v': 2,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 2,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [1, 1]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 1,
                                'v': 3,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 2]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 4]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 2,
                                'v': 4,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 3]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 4,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [2, 2]}], 'mu': 1}]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 5]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_4',
                                'irrep_id': 'E4',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 4]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'l': 1,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_3',
                                'irrep_id': 'E3',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 6]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [6, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_2',
                                'irrep_id': 'E2',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 5]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 1]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'l': 2,
                                'v': 6,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 4]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [4, 2]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 6,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [3, 3]}], 'mu': 1}]
                            }
                        ],
                        'v_max': 6
                    },
                    'generating_function': {
                        'denominator': [2, 11],
                        'numerators': [
                            {'coefficients': [1], 'irrep': 'A_1', 'irrep_id': 'A1'},
                            {
                                'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                'irrep': 'A_2',
                                'irrep_id': 'A2'
                            },
                            {'coefficients': [0, 0, 1, 0, 0, 0, 0, 0, 0, 1], 'irrep': 'E_1', 'irrep_id': 'E1'},
                            {'coefficients': [0, 0, 0, 0, 1, 0, 0, 1], 'irrep': 'E_2', 'irrep_id': 'E2'},
                            {'coefficients': [0, 0, 0, 0, 0, 1, 1], 'irrep': 'E_3', 'irrep_id': 'E3'},
                            {'coefficients': [0, 0, 0, 1, 0, 0, 0, 0, 1], 'irrep': 'E_4', 'irrep_id': 'E4'},
                            {
                                'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                'irrep': 'E_5',
                                'irrep_id': 'E5'
                            }
                        ]
                    },
                    'harmonic': {
                        'l_max_tabulated': 12,
                        'table': [
                            {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                            {'A1': 1, 'A2': 1, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                            {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1}
                        ]
                    },
                    'increment': {'A1': 1, 'A2': 1, 'E1': 2, 'E2': 2, 'E3': 2, 'E4': 2, 'E5': 2},
                    'period': 22,
                    'table': [
                        {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 0, 'E4': 0, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 0, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 0},
                        {'A1': 0, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 1, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 1},
                        {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 1, 'E3': 1, 'E4': 1, 'E5': 2}
                    ],
                    'v_max_tabulated': 12
                },
                'two_column': [
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [{'components': [{'determinant': [], 'e': Rational(1,1)}], 'mu': 1}]
                            }
                        ],
                        'dim': 1,
                        'n': 0,
                        'partition': [],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[1, 1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[2, 1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            }
                        ],
                        'dim': 2,
                        'n': 1,
                        'partition': [1],
                        'table': {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E_1',
                                'irrep_id': 'E1',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[2, 1], [2, -1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[1, 1], [1, -1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 2,
                        'partition': [2],
                        'table': {'A1': 1, 'A2': 0, 'E1': 1, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1]], 'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 2,
                        'partition': [1, 1],
                        'table': {'A1': 0, 'A2': 1, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E_5',
                                'irrep_id': 'E5',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'determinant': [[1, 1], [2, 1], [2, -1]], 'e': Rational(1,1)}],
                                        'mu': 2
                                    }
                                ]
                            }
                        ],
                        'dim': 2,
                        'n': 3,
                        'partition': [2, 1],
                        'table': {'A1': 0, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 1},
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 4,
                        'partition': [2, 2],
                        'table': {'A1': 1, 'A2': 0, 'E1': 0, 'E2': 0, 'E3': 0, 'E4': 0, 'E5': 0},
                        'twoS': 0
                    }
                ]
            }
        ]
    },
    'subgroup_lattice': {
        'counts': {
            'g_classes': 4,
            'g_classes_by_order': {'1': 1, '11': 1, '2': 1, '22': 1},
            'o3_classes': 4,
            'o3_classes_by_order': {'1': 1, '11': 1, '2': 1, '22': 1},
            'subgroups': 14
        },
        'edges': [
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n00',
                'upper': 'n01',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 11]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 11,
                'lower': 'n00',
                'upper': 'n02',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 11,
                'lower': 'n01',
                'upper': 'n03',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 11],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n02',
                'upper': 'n03',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': [
                        'E',
                        'C_11',
                        'C_11^10',
                        'C_11^2',
                        'C_11^9',
                        'C_11^3',
                        'C_11^8',
                        'C_11^4',
                        'C_11^7',
                        'C_11^5',
                        'C_11^6'
                    ],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
                }
            }
        ],
        'nodes': [
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                    'node': 'n03'
                },
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0]}],
                    'representative': {'class_ids': ['E'], 'elements': [0], 'poles': [{'kind': 'none'}], 'symbols': ['E']}
                },
                'id': 'n00',
                'index': 22,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                    'node': 'n03'
                },
                'normalizer_order': 22,
                'o3_class': 'C1',
                'o3_schoenflies': 'C_1',
                'order': 1
            },
            {
                'centralizer': {'elements': [0, 11], 'node': 'n01'},
                'class_size': 11,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 11]},
                        {'conjugator': 10, 'conjugator_symbol': 'C_11^6', 'elements': [0, 12]},
                        {'conjugator': 1, 'conjugator_symbol': 'C_11', 'elements': [0, 13]},
                        {'conjugator': 8, 'conjugator_symbol': 'C_11^7', 'elements': [0, 14]},
                        {'conjugator': 3, 'conjugator_symbol': 'C_11^2', 'elements': [0, 15]},
                        {'conjugator': 6, 'conjugator_symbol': 'C_11^8', 'elements': [0, 16]},
                        {'conjugator': 5, 'conjugator_symbol': 'C_11^3', 'elements': [0, 17]},
                        {'conjugator': 4, 'conjugator_symbol': 'C_11^9', 'elements': [0, 18]},
                        {'conjugator': 7, 'conjugator_symbol': 'C_11^4', 'elements': [0, 19]},
                        {'conjugator': 2, 'conjugator_symbol': 'C_11^10', 'elements': [0, 20]},
                        {'conjugator': 9, 'conjugator_symbol': 'C_11^5', 'elements': [0, 21]}
                    ],
                    'representative': {
                        'class_ids': ['C2', 'E'],
                        'elements': [0, 11],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_2']
                    }
                },
                'id': 'n01',
                'index': 11,
                'normal': False,
                'normalizer': {'elements': [0, 11], 'node': 'n01'},
                'normalizer_order': 2,
                'o3_class': 'C2',
                'o3_schoenflies': 'C_2',
                'order': 2
            },
            {
                'centralizer': {'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 'node': 'n02'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C11', 'C112', 'C113', 'C114', 'C115', 'E'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'C_11',
                            'C_11^10',
                            'C_11^2',
                            'C_11^9',
                            'C_11^3',
                            'C_11^8',
                            'C_11^4',
                            'C_11^7',
                            'C_11^5',
                            'C_11^6'
                        ]
                    }
                },
                'id': 'n02',
                'index': 2,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                    'node': 'n03'
                },
                'normalizer_order': 22,
                'o3_class': 'C11',
                'o3_schoenflies': 'C_11',
                'order': 11
            },
            {
                'centralizer': {'elements': [0], 'node': 'n00'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C11', 'C112', 'C113', 'C114', 'C115', 'C2', 'E'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                                    (Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11))),
                                    (Rational(1,1)*exp(2*pi*I*Rational(1,44)) + Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(5,44)) + Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(9,44)) + Rational(-1,2)*exp(2*pi*I*Rational(11,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44)) + Rational(-1,2)*exp(2*pi*I*Rational(15,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44)) + Rational(-1,2)*exp(2*pi*I*Rational(19,44))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11))),
                                    (Rational(-1,1)*exp(2*pi*I*Rational(1,44)) + Rational(1,2)*exp(2*pi*I*Rational(3,44)) + Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(7,44)) + Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(11,44)) + Rational(-1,2)*exp(2*pi*I*Rational(13,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44)) + Rational(-1,2)*exp(2*pi*I*Rational(17,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(1,2)*exp(2*pi*I*Rational(2,11)) + Rational(1,2)*exp(2*pi*I*Rational(9,11))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(3,44)) + Rational(1,2)*exp(2*pi*I*Rational(19,44))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,44)) + Rational(1,2)*exp(2*pi*I*Rational(17,44))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,11)) + Rational(-1,2)*exp(2*pi*I*Rational(3,11)) + Rational(-1,2)*exp(2*pi*I*Rational(4,11)) + Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11)) + Rational(-1,2)*exp(2*pi*I*Rational(7,11)) + Rational(-1,2)*exp(2*pi*I*Rational(8,11)) + Rational(-1,2)*exp(2*pi*I*Rational(9,11))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(7,44)) + Rational(1,2)*exp(2*pi*I*Rational(15,44))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            },
                            {
                                'cartesian': [
                                    (Rational(-1,2)*exp(2*pi*I*Rational(5,11)) + Rational(-1,2)*exp(2*pi*I*Rational(6,11))),
                                    (Rational(-1,2)*exp(2*pi*I*Rational(9,44)) + Rational(1,2)*exp(2*pi*I*Rational(13,44))),
                                    Rational(0,1)
                                ],
                                'kind': 'axis'
                            }
                        ],
                        'symbols': [
                            'E',
                            'C_11',
                            'C_11^10',
                            'C_11^2',
                            'C_11^9',
                            'C_11^3',
                            'C_11^8',
                            'C_11^4',
                            'C_11^7',
                            'C_11^5',
                            'C_11^6',
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2'
                        ]
                    }
                },
                'id': 'n03',
                'index': 1,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                    'node': 'n03'
                },
                'normalizer_order': 22,
                'o3_class': 'D11',
                'o3_schoenflies': 'D_11',
                'order': 22
            }
        ]
    },
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'A1',
            'series': {
                'axial': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 2, '1,2': 1, '1,3': 4, '2,1': 1, '2,2': 6, '3,1': 4},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'A2',
            'series': {
                'axial': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 10, '2,1': 6, '2,2': 13, '3,1': 10},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 10, '2,1': 6, '2,2': 13, '3,1': 10},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 10, '2,1': 6, '2,2': 13, '3,1': 10},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E1',
            'series': {
                'axial': {'denominator': [1, 2, 11], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
                'polar': {'denominator': [1, 2, 11], 'numerator': [1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 7, '2,1': 4, '2,2': 9, '3,1': 7},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 7, '2,1': 4, '2,2': 9, '3,1': 7},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 7, '2,1': 4, '2,2': 9, '3,1': 7},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E2',
            'series': {
                'axial': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1]},
                'polar': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E3',
            'series': {
                'axial': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 8, '2,1': 5, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 8, '2,1': 5, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 5, '1,3': 8, '2,1': 5, '2,2': 10, '3,1': 8},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E4',
            'series': {
                'axial': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]},
                'polar': {'denominator': [1, 2, 11], 'numerator': [1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 11, '2,1': 8, '2,2': 14, '3,1': 11},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 11, '2,1': 8, '2,2': 14, '3,1': 11},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 5, '1,2': 8, '1,3': 11, '2,1': 8, '2,2': 14, '3,1': 11},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E5',
            'series': {
                'axial': {'denominator': [1, 1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [1, 1, 11], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 10, '1,2': 15, '1,3': 24, '2,1': 15, '2,2': 31, '3,1': 24},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 10, '1,2': 15, '1,3': 24, '2,1': 15, '2,2': 31, '3,1': 24},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 10, '1,2': 15, '1,3': 24, '2,1': 15, '2,2': 31, '3,1': 24},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial': {'denominator': [2, 2, 11], 'numerator': [2, 3, 3, 1, 0, 0, 0, 0, 0, 1, 3, 3, 2]},
                'polar': {'denominator': [2, 2, 11], 'numerator': [2, 3, 3, 1, 0, 0, 0, 0, 0, 1, 3, 3, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 19, '1,2': 33, '1,3': 53, '2,1': 33, '2,2': 66, '3,1': 53},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 19, '1,2': 33, '1,3': 53, '2,1': 33, '2,2': 66, '3,1': 53},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 19, '1,2': 33, '1,3': 53, '2,1': 33, '2,2': 66, '3,1': 53},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial': {'denominator': [2, 2, 11], 'numerator': [3, 6, 7, 5, 3, 1, 0, 1, 3, 5, 7, 6, 3]},
                'polar': {'denominator': [2, 2, 11], 'numerator': [3, 6, 7, 5, 3, 1, 0, 1, 3, 5, 7, 6, 3]}
            }
        }
    ]
}
