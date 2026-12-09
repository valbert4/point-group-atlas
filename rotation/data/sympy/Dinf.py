# Dinf (D_inf): data/json/Dinf.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3t = {
    'cartesian_tensors': {
        'functions': [
            {
                'J': 0,
                'irreps': ['A_1'],
                'kind': 'polar',
                'name': 's',
                'poly': {'0,0,0': Rational(1,1)},
                'set': 's',
                'single_irrep': True,
                'space': 'polar-0'
            },
            {
                'J': 1,
                'irreps': ['E_1'],
                'kind': 'polar',
                'name': 'p_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['E_1'],
                'kind': 'polar',
                'name': 'p_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['A_2'],
                'kind': 'polar',
                'name': 'p_z',
                'poly': {'0,0,1': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 2,
                'irreps': ['A_1'],
                'kind': 'polar',
                'name': 'd_z2',
                'poly': {'0,0,2': Rational(2,1), '0,2,0': Rational(-1,1), '2,0,0': Rational(-1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['E_2'],
                'kind': 'polar',
                'name': 'd_x2-y2',
                'poly': {'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['E_2'],
                'kind': 'polar',
                'name': 'd_xy',
                'poly': {'1,1,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['E_1'],
                'kind': 'polar',
                'name': 'd_yz',
                'poly': {'0,1,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['E_1'],
                'kind': 'polar',
                'name': 'd_zx',
                'poly': {'1,0,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 3,
                'irreps': ['A_2'],
                'kind': 'polar',
                'name': 'f_z3',
                'poly': {'0,0,3': Rational(2,1), '0,2,1': Rational(-3,1), '2,0,1': Rational(-3,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E_1'],
                'kind': 'polar',
                'name': 'f_xz2',
                'poly': {'1,0,2': Rational(4,1), '1,2,0': Rational(-1,1), '3,0,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E_1'],
                'kind': 'polar',
                'name': 'f_yz2',
                'poly': {'0,1,2': Rational(4,1), '0,3,0': Rational(-1,1), '2,1,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E_2'],
                'kind': 'polar',
                'name': 'f_z(x2-y2)',
                'poly': {'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E_2'],
                'kind': 'polar',
                'name': 'f_xyz',
                'poly': {'1,1,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E_3'],
                'kind': 'polar',
                'name': 'f_x(x2-3y2)',
                'poly': {'1,2,0': Rational(-3,1), '3,0,0': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['E_3'],
                'kind': 'polar',
                'name': 'f_y(3x2-y2)',
                'poly': {'0,3,0': Rational(-1,1), '2,1,0': Rational(3,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 1,
                'irreps': ['E_1'],
                'kind': 'axial',
                'name': 'R_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': True,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['E_1'],
                'kind': 'axial',
                'name': 'R_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': True,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['A_2'],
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
                        'irrep': 'A_1',
                        'multiplicity': 1
                    }
                ],
                'dim': 1,
                'harmonic_dim': 1,
                'id': 'polar-0',
                'kind': 'polar',
                'multiplicities': {'A_1': 1},
                'rank': 0
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A_2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'1,0,0': Rational(1,1)}, {'0,1,0': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_1',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'polar-1',
                'kind': 'polar',
                'multiplicities': {'A_2': 1, 'E_1': 1},
                'rank': 1
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,0': Rational(1,1), '2,0,0': Rational(1,1)}, {'0,0,2': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A_1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'1,0,1': Rational(1,1)}, {'0,1,1': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)}, {'1,1,0': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_2',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'polar-2',
                'kind': 'polar',
                'multiplicities': {'A_1': 2, 'E_1': 1, 'E_2': 1},
                'rank': 2
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,1': Rational(1,1), '2,0,1': Rational(1,1)}, {'0,0,3': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A_2',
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
                        'irrep': 'E_1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)}, {'1,1,1': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'1,2,0': Rational(-3,1), '3,0,0': Rational(1,1)},
                            {'0,3,0': Rational(-1,1), '2,1,0': Rational(3,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_3',
                        'multiplicity': 1
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'polar-3',
                'kind': 'polar',
                'multiplicities': {'A_2': 2, 'E_1': 2, 'E_2': 1, 'E_3': 1},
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
                        'irrep': 'A_1',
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
                        'irrep': 'E_1',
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
                        'irrep': 'E_2',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'1,2,1': Rational(-3,1), '3,0,1': Rational(1,1)},
                            {'0,3,1': Rational(-1,1), '2,1,1': Rational(3,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_3',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'0,4,0': Rational(1,1), '2,2,0': Rational(-6,1), '4,0,0': Rational(1,1)},
                            {'1,3,0': Rational(-1,1), '3,1,0': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_4',
                        'multiplicity': 1
                    }
                ],
                'dim': 15,
                'harmonic_dim': 9,
                'id': 'polar-4',
                'kind': 'polar',
                'multiplicities': {'A_1': 3, 'E_1': 2, 'E_2': 2, 'E_3': 1, 'E_4': 1},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A_2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'1,0,0': Rational(1,1)}, {'0,1,0': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_1',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'axial-1',
                'kind': 'axial',
                'multiplicities': {'A_2': 1, 'E_1': 1},
                'rank': 1
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,0': Rational(1,1), '2,0,0': Rational(1,1)}, {'0,0,2': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A_1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'1,0,1': Rational(1,1)}, {'0,1,1': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)}, {'1,1,0': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_2',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'axial-2',
                'kind': 'axial',
                'multiplicities': {'A_1': 2, 'E_1': 1, 'E_2': 1},
                'rank': 2
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,1': Rational(1,1), '2,0,1': Rational(1,1)}, {'0,0,3': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A_2',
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
                        'irrep': 'E_1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)}, {'1,1,1': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'1,2,0': Rational(-3,1), '3,0,0': Rational(1,1)},
                            {'0,3,0': Rational(-1,1), '2,1,0': Rational(3,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_3',
                        'multiplicity': 1
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'axial-3',
                'kind': 'axial',
                'multiplicities': {'A_2': 2, 'E_1': 2, 'E_2': 1, 'E_3': 1},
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
                        'irrep': 'A_1',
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
                        'irrep': 'E_1',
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
                        'irrep': 'E_2',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1), '24': Rational(-1,1), '56': Rational(1,1)},
                            {'15': Rational(1,1), '25': Rational(-1,1), '46': Rational(-1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_3',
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
                        'irrep': 'E_4',
                        'multiplicity': 1
                    }
                ],
                'dim': 21,
                'id': 'elastic',
                'kind': 'polar',
                'multiplicities': {'A_1': 5, 'E_1': 3, 'E_2': 3, 'E_3': 1, 'E_4': 1},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [{'14': Rational(1,1), '25': Rational(-1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A_1',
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
                        'irrep': 'A_2',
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
                        'irrep': 'E_1',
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
                        'irrep': 'E_2',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '12': Rational(-1,1), '26': Rational(-2,1)},
                            {'16': Rational(2,1), '21': Rational(1,1), '22': Rational(-1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_3',
                        'multiplicity': 1
                    }
                ],
                'dim': 18,
                'id': 'piezoelectric',
                'kind': 'polar',
                'multiplicities': {'A_1': 1, 'A_2': 3, 'E_1': 4, 'E_2': 2, 'E_3': 1},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [{'41': Rational(1,1), '52': Rational(-1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A_1',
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
                        'irrep': 'A_2',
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
                        'irrep': 'E_1',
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
                        'irrep': 'E_2',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '21': Rational(-1,1), '62': Rational(-2,1)},
                            {'12': Rational(1,1), '22': Rational(-1,1), '61': Rational(2,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E_3',
                        'multiplicity': 1
                    }
                ],
                'dim': 18,
                'id': 'electrogyration',
                'kind': 'axial',
                'multiplicities': {'A_1': 1, 'A_2': 3, 'E_1': 4, 'E_2': 2, 'E_3': 1},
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
                        'irrep': 'A_1',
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
                        'irrep': 'A_2',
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
                        'irrep': 'E_1',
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
                        'irrep': 'E_2',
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
                        'irrep': 'E_3',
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
                        'irrep': 'E_4',
                        'multiplicity': 1
                    }
                ],
                'dim': 36,
                'id': 'photoelastic',
                'kind': 'polar',
                'multiplicities': {'A_1': 6, 'A_2': 2, 'E_1': 6, 'E_2': 5, 'E_3': 2, 'E_4': 1},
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
                        'irrep': 'A_1',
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
                        'irrep': 'A_2',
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
                        'irrep': 'E_1',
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
                        'irrep': 'E_2',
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
                        'irrep': 'E_3',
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
                        'irrep': 'E_4',
                        'multiplicity': 1
                    }
                ],
                'dim': 30,
                'id': 'third-harmonic',
                'kind': 'polar',
                'multiplicities': {'A_1': 4, 'A_2': 2, 'E_1': 5, 'E_2': 4, 'E_3': 2, 'E_4': 1},
                'rank': 4
            },
            {
                'dim': 81,
                'id': 'general-4',
                'kind': 'polar',
                'multiplicities': {'A_1': 10, 'A_2': 9, 'E_1': 16, 'E_2': 10, 'E_3': 4, 'E_4': 1},
                'rank': 4
            }
        ]
    },
    'character_functions': {
        'class_space': {
            'components': [
                {
                    'class_size': 2,
                    'coordinate': {'phi': 'phi = 2*pi*t', 'symbol': 't', 't0': [0, 1], 't1': [1, 2], 'unit': 'turn'},
                    'coset': 'proper',
                    'display': 'C_{\\infty}(\\phi)',
                    'distinguished_points': [
                        {'class_size': 1, 'display': 'E', 'id': 'E', 'label': 'E', 'turn': [0, 1]},
                        {'class_size': 1, 'display': 'C_2', 'id': 'C2', 'label': 'C_2', 'turn': [1, 2]}
                    ],
                    'element': 'C(phi)',
                    'haar_mass': [1, 2],
                    'id': 'Cphi',
                    'kind': 'arc',
                    'label': 'C(phi)',
                    'matrix': [['cos x', 'sin x', '0'], ['-sin x', 'cos x', '0'], ['0', '0', '1']],
                    'measure': {'density_dt': [1, 1], 'kind': 'absolutely_continuous'},
                    'square': {'component': 'Cphi', 't_multiplier': 2}
                },
                {
                    'class_size': {'reason': 'continuous-group', 'value': None},
                    'coset': 'proper',
                    'display': "\\infty C_2'",
                    'element': "C_2'(psi)",
                    'haar_mass': [1, 2],
                    'id': 'c2p',
                    'kind': 'atom',
                    'label': "C_2'",
                    'matrix': [['cos 2x', 'sin 2x', '0'], ['sin 2x', '-cos 2x', '0'], ['0', '0', '-1']],
                    'measure': {'kind': 'atom', 'mass': [1, 2]},
                    'square': {'component': 'Cphi', 'turn': [0, 1]}
                }
            ],
            'haar': {'normalisation': 'total measure exactly 1', 'symbol': 'dh', 'total_mass': [1, 1]}
        },
        'family_count': 3,
        'irrep_count': {'reason': 'continuous-group', 'value': None},
        'irrep_families': [
            {
                'chi': {
                    'Cphi': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(1,1),
                                'harmonic': {'coefficient': 0, 'constant': 0},
                                'sin': Rational(0,1)
                            }
                        ],
                        'var': 'phi'
                    },
                    'c2p': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(1,1),
                                'harmonic': {'coefficient': 0, 'constant': 0},
                                'sin': Rational(0,1)
                            }
                        ],
                        'var': 'phi'
                    }
                },
                'conjugate_of': None,
                'degeneracy': 'one irrep',
                'dim': 1,
                'frobenius_schur': 1,
                'id': 'A1',
                'image': 'C_1',
                'index': {'cardinality': 1, 'kind': 'singleton'},
                'instances': [
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 0},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'phi'
                            },
                            'c2p': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 0},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {'c2p': Rational(1,1)},
                        'chi_at_points': {'C2': Rational(1,1), 'E': Rational(1,1)},
                        'index': {'reason': 'not-defined-for-family', 'value': None},
                        'label': 'A_1'
                    }
                ],
                'kernel': 'D_inf',
                'label_template': 'A_1',
                'matrices': {
                    'basis': 'trivial',
                    'dim': 1,
                    'entries': {'Cphi': 'chi', 'c2p': 'chi'},
                    'note': 'D = [chi] on every component'
                },
                'mulliken': 'A_1'
            },
            {
                'chi': {
                    'Cphi': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(1,1),
                                'harmonic': {'coefficient': 0, 'constant': 0},
                                'sin': Rational(0,1)
                            }
                        ],
                        'var': 'phi'
                    },
                    'c2p': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(-1,1),
                                'harmonic': {'coefficient': 0, 'constant': 0},
                                'sin': Rational(0,1)
                            }
                        ],
                        'var': 'phi'
                    }
                },
                'conjugate_of': None,
                'degeneracy': 'one irrep',
                'dim': 1,
                'frobenius_schur': 1,
                'id': 'A2',
                'image': 'C_2',
                'index': {'cardinality': 1, 'kind': 'singleton'},
                'instances': [
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 0},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'phi'
                            },
                            'c2p': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 0},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {'c2p': Rational(-1,1)},
                        'chi_at_points': {'C2': Rational(1,1), 'E': Rational(1,1)},
                        'index': {'reason': 'not-defined-for-family', 'value': None},
                        'label': 'A_2'
                    }
                ],
                'kernel': 'C_inf',
                'label_template': 'A_2',
                'matrices': {
                    'basis': 'trivial',
                    'dim': 1,
                    'entries': {'Cphi': 'chi', 'c2p': 'chi'},
                    'note': 'D = [chi] on every component'
                },
                'mulliken': 'A_2'
            },
            {
                'chi': {
                    'Cphi': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(2,1),
                                'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                                'sin': Rational(0,1)
                            }
                        ],
                        'var': 'phi'
                    },
                    'c2p': {'f': 'trig', 'terms': [], 'var': 'phi'}
                },
                'conjugate_of': None,
                'degeneracy': 'one irrep of dimension 2 for every n >= 1',
                'dim': 2,
                'frobenius_schur': 1,
                'id': 'E',
                'image': 'C_infv',
                'index': {
                    'cardinality': 'countably infinite',
                    'domain': 'integers',
                    'kind': 'family',
                    'min': 1,
                    'step': 1,
                    'symbol': 'n',
                    'unbounded': True
                },
                'instances': [
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'phi'
                            },
                            'c2p': {'f': 'trig', 'terms': [], 'var': 'phi'}
                        },
                        'chi_at_atoms': {'c2p': Rational(0,1)},
                        'chi_at_points': {'C2': Rational(-2,1), 'E': Rational(2,1)},
                        'index': 1,
                        'label': 'E_1'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 2},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'phi'
                            },
                            'c2p': {'f': 'trig', 'terms': [], 'var': 'phi'}
                        },
                        'chi_at_atoms': {'c2p': Rational(0,1)},
                        'chi_at_points': {'C2': Rational(2,1), 'E': Rational(2,1)},
                        'index': 2,
                        'label': 'E_2'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'phi'
                            },
                            'c2p': {'f': 'trig', 'terms': [], 'var': 'phi'}
                        },
                        'chi_at_atoms': {'c2p': Rational(0,1)},
                        'chi_at_points': {'C2': Rational(-2,1), 'E': Rational(2,1)},
                        'index': 3,
                        'label': 'E_3'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 4},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'phi'
                            },
                            'c2p': {'f': 'trig', 'terms': [], 'var': 'phi'}
                        },
                        'chi_at_atoms': {'c2p': Rational(0,1)},
                        'chi_at_points': {'C2': Rational(2,1), 'E': Rational(2,1)},
                        'index': 4,
                        'label': 'E_4'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'phi'
                            },
                            'c2p': {'f': 'trig', 'terms': [], 'var': 'phi'}
                        },
                        'chi_at_atoms': {'c2p': Rational(0,1)},
                        'chi_at_points': {'C2': Rational(-2,1), 'E': Rational(2,1)},
                        'index': 5,
                        'label': 'E_5'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 6},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'phi'
                            },
                            'c2p': {'f': 'trig', 'terms': [], 'var': 'phi'}
                        },
                        'chi_at_atoms': {'c2p': Rational(0,1)},
                        'chi_at_points': {'C2': Rational(2,1), 'E': Rational(2,1)},
                        'index': 6,
                        'label': 'E_6'
                    }
                ],
                'kernel': 'C_n',
                'label_template': 'E_n',
                'matrices': {
                    'basis': 'axial-monomial (CONVENTIONS.md section 9), harmonic k = n, z-parity exponent a = 0',
                    'basis_complex': '{(x-iy)^n z^a, (x+iy)^n z^a},  a = 0',
                    'basis_real': '{(e1 + e2)/sqrt2, (e1 - e2)/(i sqrt2)}, e1, e2 the complex basis',
                    'dim': 2,
                    'entries': {
                        'Cphi': {
                            'complex': {'diag': ['exp(-i n x)', 'exp(+i n x)'], 'form': 'diagonal'},
                            'det': 1,
                            'kind': 'rotation',
                            'real': [['cos(n x)', '-sin(n x)'], ['sin(n x)', 'cos(n x)']],
                            'trace': '2 cos(n x)'
                        },
                        'c2p': {
                            'complex': {'antidiag': ['exp(+i 2n x)', 'exp(-i 2n x)'], 'form': 'anti-diagonal'},
                            'det': -1,
                            'kind': 'reflection',
                            'real': [['cos(2n x)', '-sin(2n x)'], ['-sin(2n x)', '-cos(2n x)']],
                            'trace': '0'
                        }
                    },
                    'note': "x is the component's angle: C(x) = rotation by x about z; i C(x); sigma_v(x) = mirror in the vertical plane containing the horizontal direction at azimuth x from +x; C_2'(x) = rotation by pi about the horizontal axis at azimuth x.  w = P11 + i P12 and s = P33 of the row-vector matrix P (CONVENTIONS.md section 4), so w = exp(i x), -exp(i x), exp(2i x), exp(2i x) and s = +1, -1, +1, -1 respectively.  Products compose as P(gh) = P(g) P(h): sigma_h C_2'(psi) = sigma_v(psi), i C_2'(psi) = sigma_v(psi + pi/2), C(phi) sigma_v(psi) = sigma_v(psi - phi/2).",
                    'similarity': {'U': '(1/sqrt2)[[1,1],[i,-i]]', 'relation': 'D_real = U D_complex U^dag'}
                },
                'mulliken': 'E_n'
            }
        ],
        'materialised_index_range': [1, 6]
    },
    'clebsch_gordan': {
        'group': 'D_inf',
        'kind': 'family-law',
        'rules': [
            'A_i (x) A_j: characters multiply; C = [1]',
            'lambda (x) E_n = E_n: |1> = e1, |2> = sigma e2, sigma = lambda(sigma_v(xz)) on C_inf_v and D_inf_h, lambda(C_2x) on D_inf; E_n (x) lambda has the same C with the factors in the other order',
            'E_m (x) E_n = E_(m+n) + E_|m-n| for m != n, every coefficient +1: E_(m+n) has |1> = e1 f1, |2> = e2 f2; E_|m-n| has |1> = e1 f2, |2> = e2 f1 if m > n, and |1> = e2 f1, |2> = e1 f2 if m < n',
            'E_n (x) E_n = A_1 + A_2 + E_2n: A_1, A_2 = (e1 f2 +- eps e2 f1)/sqrt2 (N = 2), eps = -1 only for E_ng (x) E_nu of D_inf_h, else +1; E_2n as above'
        ]
    },
    'domain': 'continuous',
    'fundamental_domain': {
        'cell': {
            'alpha': {'turn': [0, 1]},
            'beta': {'t0': [0, 1], 't1': [1, 4]},
            'gamma': {'t0': [-1, 2], 't1': [1, 2]},
            'shape': 'slice',
            'volume_element': 'sin(beta) dbeta dgamma'
        },
        'components': ['proper', 'improper'],
        'harmonics': {
            'blocks': 'rotation/Dinf#/subduction_basis',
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
                'denominator': [2, 2],
                'numerators': [
                    {'coefficients': [1, 0, 3], 'irrep_id': 'A1', 'parity': '(-1)^J'},
                    {'coefficients': [1, 0, 3], 'irrep_id': 'A1', 'parity': '-(-1)^J'}
                ]
            },
            'norm': {
                'divisor': {'coefficient': 2, 'constant': 1, 'index_symbol': 'J'},
                'rule': 'the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)',
                'volume': 'rotation/Dinf#/fundamental_domain/volumes/domain'
            },
            'rule': "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
            'trivial': 'A1'
        },
        'space': {
            'lens': {'reason': 'not-defined-for-family', 'value': None},
            'name': 'projective plane'
        },
        'volumes': {
            'cell': {'coefficient': [2, 1], 'dimension': 2, 'pi_power': 1},
            'domain': {'coefficient': [4, 1], 'dimension': 2, 'pi_power': 1},
            'group': {'coefficient': [4, 1], 'dimension': 1, 'pi_power': 1},
            'o3': {'coefficient': [16, 1], 'dimension': 3, 'pi_power': 2}
        }
    },
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'families': ['A1', 'A2', 'E'],
        'family_labels': {'A1': 'A_1', 'A2': 'A_2', 'E': 'E_n'},
        'identity': 'A1',
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'family': 'A1'},
                'b': {'family': 'A1'},
                'condition': 'always',
                'display': 'A_1 (x) A_1 = A_1',
                'terms': [{'family': 'A1', 'mult': 1}]
            },
            {
                'a': {'family': 'A1'},
                'b': {'family': 'A2'},
                'condition': 'always',
                'display': 'A_1 (x) A_2 = A_2',
                'terms': [{'family': 'A2', 'mult': 1}]
            },
            {
                'a': {'family': 'A1'},
                'b': {'family': 'E', 'index': 'n'},
                'condition': 'always',
                'display': 'A_1 (x) E_n = E_n',
                'terms': [{'family': 'E', 'index': 'n', 'mult': 1}]
            },
            {
                'a': {'family': 'A2'},
                'b': {'family': 'A2'},
                'condition': 'always',
                'display': 'A_2 (x) A_2 = A_1',
                'terms': [{'family': 'A1', 'mult': 1}]
            },
            {
                'a': {'family': 'A2'},
                'b': {'family': 'E', 'index': 'n'},
                'condition': 'always',
                'display': 'A_2 (x) E_n = E_n',
                'terms': [{'family': 'E', 'index': 'n', 'mult': 1}]
            },
            {
                'a': {'family': 'E', 'index': 'm'},
                'b': {'family': 'E', 'index': 'n'},
                'condition': 'm != n',
                'display': 'E_m (x) E_n = E_{m+n} + E_{|m-n|}   (m != n)',
                'terms': [
                    {'family': 'E', 'index': 'm+n', 'mult': 1},
                    {'family': 'E', 'index': '|m-n|', 'mult': 1}
                ]
            },
            {
                'a': {'family': 'E', 'index': 'm'},
                'b': {'family': 'E', 'index': 'n'},
                'condition': 'm == n',
                'display': 'E_m (x) E_n = A_1 + A_2 + E_{2n}   (m == n)',
                'terms': [
                    {'family': 'A1', 'mult': 1},
                    {'family': 'A2', 'mult': 1},
                    {'family': 'E', 'index': '2n', 'mult': 1}
                ]
            }
        ],
        'squares': [
            {
                'antisymmetric': [],
                'display': 'A_1 (x) A_1 = A_1',
                'family': 'A1',
                'symmetric': [{'family': 'A1', 'mult': 1}]
            },
            {
                'antisymmetric': [],
                'display': 'A_2 (x) A_2 = A_1',
                'family': 'A2',
                'symmetric': [{'family': 'A1', 'mult': 1}]
            },
            {
                'antisymmetric': [{'family': 'A2', 'mult': 1}],
                'display': 'E_n (x) E_n = A_1 + E_{2n} + {A_2}',
                'family': 'E',
                'index': 'n',
                'symmetric': [{'family': 'A1', 'mult': 1}, {'family': 'E', 'index': '2n', 'mult': 1}]
            }
        ]
    },
    'group': {
        'abstract_type': 'O(2)',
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
        'center': {
            'index': {'reason': 'continuous-group', 'value': None},
            'o3_class': 'C2',
            'order': 2,
            'schoenflies': 'C_2'
        },
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'schoenflies': 'C_2h'
        },
        'commutator_subgroup': {
            'index': 2,
            'o3_class': 'Cinf',
            'order': {'reason': 'continuous-group', 'value': None},
            'schoenflies': 'C_inf'
        },
        'contains_inversion': False,
        'contains_sigma_h': False,
        'conway_smith': {'reason': 'not-in-source', 'value': None},
        'crystal_family': {'reason': 'not-defined-for-family', 'value': None},
        'crystal_system': {'reason': 'not-defined-for-family', 'value': None},
        'crystallographic': False,
        'determinant_character': 'A1',
        'family': {'reason': 'not-defined-for-family', 'value': None},
        'gap_smallgroup_id': {'reason': 'continuous-group', 'value': None},
        'hermann_mauguin': 'inf2',
        'hk': {'reason': 'not-defined-for-family', 'value': None},
        'ihrig_golubitsky': 'O(2)',
        'lattices': {'reason': 'not-defined-for-family', 'value': None},
        'laue_class': {'index': 2, 'schoenflies': 'D_infh'},
        'limit_of': {'family': 'Dn'},
        'normalizer': {'index': 2, 'schoenflies': 'D_infh'},
        'o3_conjugates': [],
        'olive': 'O(2)',
        'orbifold': {'reason': 'not-in-source', 'value': None},
        'order': {'reason': 'continuous-group', 'value': None},
        'polar': False,
        'principal_axis': [0, 0, 1],
        'product_form': {
            'count': {'direct': 0, 'semidirect': 1},
            'decomposable': True,
            'direct': [],
            'rotation_subgroup': {'improper_complements': [], 'index': 1, 'o3_class': 'Dinf', 'schoenflies': 'D_inf'},
            'semidirect': [
                {
                    'H': {
                        'class_ids': ['Cphi'],
                        'class_size': 1,
                        'index': 2,
                        'o3_class': 'Cinf',
                        'order': {'reason': 'continuous-group', 'value': None},
                        'schoenflies': 'C_inf'
                    },
                    'K': {
                        'class_ids': ['E', 'c2p'],
                        'class_size': {'reason': 'continuous-group', 'value': None},
                        'o3_class': 'C2',
                        'order': 2,
                        'schoenflies': 'C_2'
                    },
                    'symbol': 'C_inf : C_2'
                }
            ]
        },
        'rotation_subgroup': 'D_inf',
        'schoenflies': 'D_inf',
        'schoenflies_unicode': 'D_\u221e',
        'symmetry_number': {'reason': 'not-in-source', 'value': None},
        'type': 'I'
    },
    'invariants': {
        'hilbert_series': {'denominator': [2, 2], 'numerator': [1]},
        'polynomial_ring': True,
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
        'condition_grammar': ['always', 'J even', 'J odd', 'J < 2n', 'J >= 2n'],
        'families': [
            {
                'family': 'A1',
                'rules': {
                    'axial': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'polar': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}]
                }
            },
            {
                'family': 'A2',
                'rules': {
                    'axial': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}],
                    'polar': [{'condition': 'J even', 'count': 1}, {'condition': 'J odd', 'count': 0}]
                }
            },
            {
                'family': 'E',
                'from': '1',
                'index': 'n',
                'rules': {
                    'axial': [{'condition': 'J < 2n', 'count': 1}, {'condition': 'J >= 2n', 'count': 2}],
                    'polar': [{'condition': 'J < 2n', 'count': 1}, {'condition': 'J >= 2n', 'count': 2}]
                }
            }
        ],
        'file': 'data/level_couplings/Dinf.json.gz',
        'levels': [
            {
                'dimension': 1,
                'level': 'A1',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 0, 1, 0, 1]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2], 'numerator': [1]},
                    'polar': {'denominator': [2], 'numerator': [1]}
                }
            },
            {
                'dimension': 1,
                'level': 'A2',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 0, 1, 0, 1]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2], 'numerator': [1]},
                    'polar': {'denominator': [2], 'numerator': [1]}
                }
            },
            {
                'dimension': 2,
                'index': '1',
                'level': 'E',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'E', 'multiplicity': 1}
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
                    'axial': {'denominator': [1], 'numerator': [1, 0, 1]},
                    'polar': {'denominator': [1], 'numerator': [1, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'index': '2',
                'level': 'E',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'E', 'multiplicity': 1}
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
                    'axial': {'denominator': [1], 'numerator': [1, 0, 0, 0, 1]},
                    'polar': {'denominator': [1], 'numerator': [1, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'index': '3',
                'level': 'E',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'index': '6', 'irrep': 'E', 'multiplicity': 1}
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
                    'axial': {'denominator': [1], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [1], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 2,
                'index': '4',
                'level': 'E',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'index': '8', 'irrep': 'E', 'multiplicity': 1}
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
                    'axial': {'denominator': [1], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [1], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 2},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'E', 'multiplicity': 2},
                        {'index': '2', 'irrep': 'E', 'multiplicity': 1}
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
                    'axial': {'denominator': [2], 'numerator': [2, 3, 3, 1]},
                    'polar': {'denominator': [2], 'numerator': [2, 3, 3, 1]}
                }
            },
            {
                'dimension': 5,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 3},
                        {'irrep': 'A2', 'multiplicity': 2},
                        {'index': '1', 'irrep': 'E', 'multiplicity': 4},
                        {'index': '2', 'irrep': 'E', 'multiplicity': 3},
                        {'index': '3', 'irrep': 'E', 'multiplicity': 2},
                        {'index': '4', 'irrep': 'E', 'multiplicity': 1}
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
                    'axial': {'denominator': [2], 'numerator': [3, 6, 7, 5, 3, 1]},
                    'polar': {'denominator': [2], 'numerator': [3, 6, 7, 5, 3, 1]}
                }
            }
        ],
        'symbols': {'index': 'n', 'rank': 'J'}
    },
    'orbifold': {'reason': 'continuous-group', 'value': None},
    'orbit_space': {
        'kind': 'arc',
        'strata': [
            {
                'orbit': 'pair of poles',
                'position': 't0',
                'stabilizer': {'o3_class': 'Cinf', 'schoenflies': 'C_inf'}
            },
            {
                'orbit': 'pair of circles',
                'position': 'interior',
                'stabilizer': {'o3_class': 'C1', 'schoenflies': 'C_1'}
            },
            {
                'orbit': 'equator',
                'position': 't1',
                'stabilizer': {'o3_class': 'D1', 'schoenflies': 'D_1'}
            }
        ],
        'theta': {'t0': [0, 1], 't1': [1, 4]}
    },
    'schema': 'point-group-atlas/group-continuous/1',
    'subduction_basis': {
        'allowed_m': {
            'families': [
                {'family': 'A1', 'label_template': 'A_1', 'm': '0'},
                {'family': 'A2', 'label_template': 'A_2', 'm': '0'},
                {'family': 'E', 'label_template': 'E_n', 'm': 'n, -n'}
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
                {'even': '1', 'family': 'A1', 'label_template': 'A_1', 'odd': '0'},
                {'even': '0', 'family': 'A2', 'label_template': 'A_2', 'odd': '1'},
                {'even': '[n <= J]', 'family': 'E', 'label_template': 'E_n', 'odd': '[n <= J]'}
            ],
            'parity_label_map': {
                'A_1': 'A_1',
                'A_2': 'A_2',
                'E_1': 'E_1',
                'E_10': 'E_10',
                'E_2': 'E_2',
                'E_3': 'E_3',
                'E_4': 'E_4',
                'E_5': 'E_5',
                'E_6': 'E_6',
                'E_7': 'E_7',
                'E_8': 'E_8',
                'E_9': 'E_9'
            },
            'parity_rule': 'D^(J,-(-1)^J)|G = (D^(J,(-1)^J)|G) (x) det_G: at the other parity a block keeps its kets and its label is multiplied by det_G (parity_label_map); inside a 2-D block the partner order, the sign of mu = 2 and the factor i are set by rule 4 at that parity (CONVENTIONS.md section 14.1)',
            'self_conjugacy_condition': 'm = 0',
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
                    'irrep': 'E_6',
                    'irrep_id': 'E6',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 6,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 2}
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
                    'irrep': 'E_6',
                    'irrep_id': 'E6',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 6,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 2,
                    'irrep': 'E_7',
                    'irrep_id': 'E7',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 7}], 'mu': 2}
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
                    'irrep': 'E_6',
                    'irrep_id': 'E6',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 6,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 2}
                    ]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'irrep': 'E_7',
                    'irrep_id': 'E7',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'irrep': 'E_8',
                    'irrep_id': 'E8',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 8,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 2}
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
                    'irrep': 'E_6',
                    'irrep_id': 'E6',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 6,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_7',
                    'irrep_id': 'E7',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 7}], 'mu': 2}
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_8',
                    'irrep_id': 'E8',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 8,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -8}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 8}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 2,
                    'irrep': 'E_9',
                    'irrep_id': 'E9',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -9}], 'mu': 1},
                        {'components': [{'e': Rational(-1,1), 'm': 9}], 'mu': 2}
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
                    'irrep': 'E_6',
                    'irrep_id': 'E6',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 6,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_7',
                    'irrep_id': 'E7',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 7,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_8',
                    'irrep_id': 'E8',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 8,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 2}
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_9',
                    'irrep_id': 'E9',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 9,
                    'vectors': [
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -9}],
                            'mu': 1
                        },
                        {
                            'components': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 9}],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'irrep': 'E_10',
                    'irrep_id': 'E10',
                    'kappa': 1,
                    'kind': 'partner_pair',
                    'seed_m': 10,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'm': -10}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'm': 10}], 'mu': 2}
                    ]
                }
            ],
            'vector_count': 121
        },
        'generating_function': {
            'families': [
                {'denominator': [2], 'family': 'A1', 'label_template': 'A_1', 'numerator': '1'},
                {'denominator': [2], 'family': 'A2', 'label_template': 'A_2', 'numerator': 't'},
                {'denominator': [1], 'family': 'E', 'label_template': 'E_n', 'numerator': 't^n'}
            ]
        },
        'status': 'closed-form'
    },
    'subduction_o3': {
        'J_range': [0, 12],
        'instances': [
            {'J': 0, 'parity': 1, 'terms': [{'irrep': 'A_1', 'multiplicity': 1}]},
            {'J': 0, 'parity': -1, 'terms': [{'irrep': 'A_1', 'multiplicity': 1}]},
            {
                'J': 1,
                'parity': 1,
                'terms': [{'irrep': 'A_2', 'multiplicity': 1}, {'irrep': 'E_1', 'multiplicity': 1}]
            },
            {
                'J': 1,
                'parity': -1,
                'terms': [{'irrep': 'A_2', 'multiplicity': 1}, {'irrep': 'E_1', 'multiplicity': 1}]
            },
            {
                'J': 2,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1}
                ]
            },
            {
                'J': 2,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1}
                ]
            },
            {
                'J': 3,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_2', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1}
                ]
            },
            {
                'J': 3,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_2', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1}
                ]
            },
            {
                'J': 4,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1}
                ]
            },
            {
                'J': 4,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1}
                ]
            },
            {
                'J': 5,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_2', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1}
                ]
            },
            {
                'J': 5,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_2', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1}
                ]
            },
            {
                'J': 6,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1}
                ]
            },
            {
                'J': 6,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1}
                ]
            },
            {
                'J': 7,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_2', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1}
                ]
            },
            {
                'J': 7,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_2', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1}
                ]
            },
            {
                'J': 8,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1},
                    {'irrep': 'E_8', 'multiplicity': 1}
                ]
            },
            {
                'J': 8,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1},
                    {'irrep': 'E_8', 'multiplicity': 1}
                ]
            },
            {
                'J': 9,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_2', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1},
                    {'irrep': 'E_8', 'multiplicity': 1},
                    {'irrep': 'E_9', 'multiplicity': 1}
                ]
            },
            {
                'J': 9,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_2', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1},
                    {'irrep': 'E_8', 'multiplicity': 1},
                    {'irrep': 'E_9', 'multiplicity': 1}
                ]
            },
            {
                'J': 10,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1},
                    {'irrep': 'E_8', 'multiplicity': 1},
                    {'irrep': 'E_9', 'multiplicity': 1},
                    {'irrep': 'E_10', 'multiplicity': 1}
                ]
            },
            {
                'J': 10,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1},
                    {'irrep': 'E_8', 'multiplicity': 1},
                    {'irrep': 'E_9', 'multiplicity': 1},
                    {'irrep': 'E_10', 'multiplicity': 1}
                ]
            },
            {
                'J': 11,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_2', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1},
                    {'irrep': 'E_8', 'multiplicity': 1},
                    {'irrep': 'E_9', 'multiplicity': 1},
                    {'irrep': 'E_10', 'multiplicity': 1},
                    {'irrep': 'E_11', 'multiplicity': 1}
                ]
            },
            {
                'J': 11,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_2', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1},
                    {'irrep': 'E_8', 'multiplicity': 1},
                    {'irrep': 'E_9', 'multiplicity': 1},
                    {'irrep': 'E_10', 'multiplicity': 1},
                    {'irrep': 'E_11', 'multiplicity': 1}
                ]
            },
            {
                'J': 12,
                'parity': 1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1},
                    {'irrep': 'E_8', 'multiplicity': 1},
                    {'irrep': 'E_9', 'multiplicity': 1},
                    {'irrep': 'E_10', 'multiplicity': 1},
                    {'irrep': 'E_11', 'multiplicity': 1},
                    {'irrep': 'E_12', 'multiplicity': 1}
                ]
            },
            {
                'J': 12,
                'parity': -1,
                'terms': [
                    {'irrep': 'A_1', 'multiplicity': 1},
                    {'irrep': 'E_1', 'multiplicity': 1},
                    {'irrep': 'E_2', 'multiplicity': 1},
                    {'irrep': 'E_3', 'multiplicity': 1},
                    {'irrep': 'E_4', 'multiplicity': 1},
                    {'irrep': 'E_5', 'multiplicity': 1},
                    {'irrep': 'E_6', 'multiplicity': 1},
                    {'irrep': 'E_7', 'multiplicity': 1},
                    {'irrep': 'E_8', 'multiplicity': 1},
                    {'irrep': 'E_9', 'multiplicity': 1},
                    {'irrep': 'E_10', 'multiplicity': 1},
                    {'irrep': 'E_11', 'multiplicity': 1},
                    {'irrep': 'E_12', 'multiplicity': 1}
                ]
            }
        ],
        'rule': 'D^(J,p) | D_inf  = [A_1 if J even else A_2] + sum_{n=1..J} E_n   [independent of p]'
    },
    'subduction_subgroups': {
        'continuous': [
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'index': 2,
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'family': 'A',
                                'index': 0,
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': '1', 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'family': 'A1',
                        'terms': [{'family': 'A', 'index': 0, 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'family': 'A',
                                'index': 0,
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': '1', 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'family': 'A2',
                        'terms': [{'family': 'A', 'index': 0, 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'family': '1E',
                                'index': 'n',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': '1', 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'family': '2E',
                                'index': 'n',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': '1', 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'family': 'E',
                        'terms': [
                            {'family': '1E', 'index': 'n', 'multiplicity': 1},
                            {'family': '2E', 'index': 'n', 'multiplicity': 1}
                        ]
                    }
                ],
                'subgroup': {'o3_class': 'Cinf', 'schoenflies': 'C_inf'},
                'transversal': [{'component': 'Cphi', 'turn': [0, 1]}, {'component': 'c2p', 'turn': [0, 1]}]
            }
        ],
        'count': {'alternative_tables': 2, 'continuous': 1, 'finite': 24},
        'finite': [
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [{'component': 'Cphi', 'turn': [0, 1]}],
                'monomorphism': {'count': 1, 'determined': True, 'distinct_subductions': 1, 'map': [0], 'setting': []},
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 1,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 1, 'family': 'Cn', 'o3_class': 'C1', 'order': 1, 'schoenflies': 'C_1'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [{'component': 'Cphi', 'turn': [0, 1]}, {'component': 'Cphi', 'turn': [1, 2]}],
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 2], 'h_index': 1, 'h_symbol': 'C_2'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 2,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'projection'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 2,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'projection'
                                    }
                                ],
                                'n': 1,
                                'terms': [{'irrep': 'B', 'multiplicity': 2}]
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
                                'n': 2,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 2, 'family': 'Cn', 'o3_class': 'C2', 'order': 2, 'schoenflies': 'C_2'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 3]},
                    {'component': 'Cphi', 'turn': [2, 3]}
                ],
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 3], 'h_index': 1, 'h_symbol': 'C_3'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 3,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 2,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 3, 'family': 'Cn', 'o3_class': 'C3', 'order': 3, 'schoenflies': 'C_3'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 4]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'Cphi', 'turn': [3, 4]}
                ],
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 4], 'h_index': 1, 'h_symbol': 'C_4'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 4,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'projection'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 2,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'projection'
                                    }
                                ],
                                'n': 2,
                                'terms': [{'irrep': 'B', 'multiplicity': 2}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 3,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 4,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 4, 'family': 'Cn', 'o3_class': 'C4', 'order': 4, 'schoenflies': 'C_4'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 5]},
                    {'component': 'Cphi', 'turn': [2, 5]},
                    {'component': 'Cphi', 'turn': [3, 5]},
                    {'component': 'Cphi', 'turn': [4, 5]}
                ],
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 5], 'h_index': 1, 'h_symbol': 'C_5'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 5,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 3,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 5, 'family': 'Cn', 'o3_class': 'C5', 'order': 5, 'schoenflies': 'C_5'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 6]},
                    {'component': 'Cphi', 'turn': [1, 3]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'Cphi', 'turn': [2, 3]},
                    {'component': 'Cphi', 'turn': [5, 6]}
                ],
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 6], 'h_index': 1, 'h_symbol': 'C_6'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 6,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'projection'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 2,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'projection'
                                    }
                                ],
                                'n': 3,
                                'terms': [{'irrep': 'B', 'multiplicity': 2}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 6, 'family': 'Cn', 'o3_class': 'C6', 'order': 6, 'schoenflies': 'C_6'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 7]},
                    {'component': 'Cphi', 'turn': [2, 7]},
                    {'component': 'Cphi', 'turn': [3, 7]},
                    {'component': 'Cphi', 'turn': [4, 7]},
                    {'component': 'Cphi', 'turn': [5, 7]},
                    {'component': 'Cphi', 'turn': [6, 7]}
                ],
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 7], 'h_index': 1, 'h_symbol': 'C_7'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 7,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}, {'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}, {'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 7,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 7, 'family': 'Cn', 'o3_class': 'C7', 'order': 7, 'schoenflies': 'C_7'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 8]},
                    {'component': 'Cphi', 'turn': [1, 4]},
                    {'component': 'Cphi', 'turn': [3, 8]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'Cphi', 'turn': [5, 8]},
                    {'component': 'Cphi', 'turn': [3, 4]},
                    {'component': 'Cphi', 'turn': [7, 8]}
                ],
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 8], 'h_index': 1, 'h_symbol': 'C_8'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 8,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}, {'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'projection'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 2,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'projection'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': 'B', 'multiplicity': 2}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}, {'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 8,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 8, 'family': 'Cn', 'o3_class': 'C8', 'order': 8, 'schoenflies': 'C_8'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 9]},
                    {'component': 'Cphi', 'turn': [2, 9]},
                    {'component': 'Cphi', 'turn': [1, 3]},
                    {'component': 'Cphi', 'turn': [4, 9]},
                    {'component': 'Cphi', 'turn': [5, 9]},
                    {'component': 'Cphi', 'turn': [2, 3]},
                    {'component': 'Cphi', 'turn': [7, 9]},
                    {'component': 'Cphi', 'turn': [8, 9]}
                ],
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 9], 'h_index': 1, 'h_symbol': 'C_9'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 9,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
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
                                'n': 4,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}, {'irrep': '2E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}, {'irrep': '2E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}, {'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 9,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 9, 'family': 'Cn', 'o3_class': 'C9', 'order': 9, 'schoenflies': 'C_9'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 10]},
                    {'component': 'Cphi', 'turn': [1, 5]},
                    {'component': 'Cphi', 'turn': [3, 10]},
                    {'component': 'Cphi', 'turn': [2, 5]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'Cphi', 'turn': [3, 5]},
                    {'component': 'Cphi', 'turn': [7, 10]},
                    {'component': 'Cphi', 'turn': [4, 5]},
                    {'component': 'Cphi', 'turn': [9, 10]}
                ],
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 10], 'h_index': 1, 'h_symbol': 'C_10'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 10,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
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
                                'n': 4,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}, {'irrep': '2E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'projection'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 2,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'projection'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': 'B', 'multiplicity': 2}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}, {'irrep': '2E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}, {'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 9,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 10,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 10, 'family': 'Cn', 'o3_class': 'C10', 'order': 10, 'schoenflies': 'C_10'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 11]},
                    {'component': 'Cphi', 'turn': [2, 11]},
                    {'component': 'Cphi', 'turn': [3, 11]},
                    {'component': 'Cphi', 'turn': [4, 11]},
                    {'component': 'Cphi', 'turn': [5, 11]},
                    {'component': 'Cphi', 'turn': [6, 11]},
                    {'component': 'Cphi', 'turn': [7, 11]},
                    {'component': 'Cphi', 'turn': [8, 11]},
                    {'component': 'Cphi', 'turn': [9, 11]},
                    {'component': 'Cphi', 'turn': [10, 11]}
                ],
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 11], 'h_index': 1, 'h_symbol': 'C_11'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 11,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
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
                                'n': 4,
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
                                'n': 5,
                                'terms': [{'irrep': '1E5', 'multiplicity': 1}, {'irrep': '2E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': '1E5', 'multiplicity': 1}, {'irrep': '2E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}, {'irrep': '2E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}, {'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 9,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 10,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 11,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 11, 'family': 'Cn', 'o3_class': 'C11', 'order': 11, 'schoenflies': 'C_11'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 12]},
                    {'component': 'Cphi', 'turn': [1, 6]},
                    {'component': 'Cphi', 'turn': [1, 4]},
                    {'component': 'Cphi', 'turn': [1, 3]},
                    {'component': 'Cphi', 'turn': [5, 12]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'Cphi', 'turn': [7, 12]},
                    {'component': 'Cphi', 'turn': [2, 3]},
                    {'component': 'Cphi', 'turn': [3, 4]},
                    {'component': 'Cphi', 'turn': [5, 6]},
                    {'component': 'Cphi', 'turn': [11, 12]}
                ],
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 12], 'h_index': 1, 'h_symbol': 'C_12'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_inf'},
                'period': 12,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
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
                                'n': 4,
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
                                'n': 5,
                                'terms': [{'irrep': '1E5', 'multiplicity': 1}, {'irrep': '2E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'projection'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B',
                                        'kappa': 2,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'projection'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': 'B', 'multiplicity': 2}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': '1E5', 'multiplicity': 1}, {'irrep': '2E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}, {'irrep': '2E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 9,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}, {'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 10,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}, {'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 11,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 12,
                                'terms': [{'irrep': 'A', 'multiplicity': 2}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 12, 'family': 'Cn', 'o3_class': 'C12', 'order': 12, 'schoenflies': 'C_12'}
            },
            {
                'centralizer': {'order': 4, 'schoenflies': 'D_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [{'component': 'Cphi', 'turn': [0, 1]}, {'component': 'c2p', 'turn': [0, 1]}],
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1],
                    'setting': [{'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 1, 'h_symbol': 'C_2'}]
                },
                'normal': False,
                'normalizer': {'order': 4, 'schoenflies': 'D_2'},
                'period': 2,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 1, 'family': 'Dn', 'o3_class': 'D1', 'order': 2, 'schoenflies': 'D_1'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 2, 1, 3],
                        'setting': [
                            {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 1, 'h_symbol': 'C_2'},
                            {'g_component': 'Cphi', 'g_turn': [1, 2], 'h_index': 2, 'h_symbol': 'C_2'}
                        ],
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
                                'family': 'A1',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'family': 'A2',
                                'terms': [{'irrep': 'B3', 'multiplicity': 1}]
                            },
                            {
                                'dim': 2,
                                'family': 'E',
                                'residues': [
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(2,1),
                                                'irrep': 'B1',
                                                'kappa': 1,
                                                'partners': [
                                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                                ],
                                                'separation': 'unique'
                                            },
                                            {
                                                'N': Rational(2,1),
                                                'irrep': 'B2',
                                                'kappa': 1,
                                                'partners': [
                                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                                ],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 1,
                                        'terms': [{'irrep': 'B1', 'multiplicity': 1}, {'irrep': 'B2', 'multiplicity': 1}]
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
                                                'irrep': 'B3',
                                                'kappa': 1,
                                                'partners': [
                                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                                ],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 2,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B3', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    },
                    {
                        'map': [0, 2, 3, 1],
                        'setting': [
                            {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 1, 'h_symbol': 'C_2'},
                            {'g_component': 'c2p', 'g_turn': [1, 4], 'h_index': 2, 'h_symbol': 'C_2'}
                        ],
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
                                'family': 'A1',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'family': 'A2',
                                'terms': [{'irrep': 'B2', 'multiplicity': 1}]
                            },
                            {
                                'dim': 2,
                                'family': 'E',
                                'residues': [
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(2,1),
                                                'irrep': 'B1',
                                                'kappa': 1,
                                                'partners': [
                                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                                ],
                                                'separation': 'unique'
                                            },
                                            {
                                                'N': Rational(2,1),
                                                'irrep': 'B3',
                                                'kappa': 1,
                                                'partners': [
                                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                                ],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 1,
                                        'terms': [{'irrep': 'B1', 'multiplicity': 1}, {'irrep': 'B3', 'multiplicity': 1}]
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
                                                'irrep': 'B2',
                                                'kappa': 1,
                                                'partners': [
                                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                                ],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 2,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B2', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
                'centralizer': {'order': 4, 'schoenflies': 'D_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 4]}
                ],
                'monomorphism': {
                    'count': 6,
                    'determined': False,
                    'distinct_subductions': 3,
                    'map': [0, 1, 2, 3],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 2], 'h_index': 1, 'h_symbol': 'C_2'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 2, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 8, 'schoenflies': 'D_4'},
                'period': 2,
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
                        'family': 'A1',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'B1',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'family': 'A2',
                        'terms': [{'irrep': 'B1', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B3',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 1,
                                'terms': [{'irrep': 'B2', 'multiplicity': 1}, {'irrep': 'B3', 'multiplicity': 1}]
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
                                        'irrep': 'B1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 2,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B1', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 2, 'family': 'Dn', 'o3_class': 'D2', 'order': 4, 'schoenflies': 'D_2'}
            },
            {
                'centralizer': {'order': 2, 'schoenflies': 'C_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 3]},
                    {'component': 'Cphi', 'turn': [2, 3]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 6]},
                    {'component': 'c2p', 'turn': [1, 3]}
                ],
                'monomorphism': {
                    'count': 6,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 3], 'h_index': 1, 'h_symbol': 'C_3'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 3, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 12, 'schoenflies': 'D_6'},
                'period': 6,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 2,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 3,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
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
                                'n': 4,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 3, 'family': 'Dn', 'o3_class': 'D3', 'order': 6, 'schoenflies': 'D_3'}
            },
            {
                'centralizer': {'order': 2, 'schoenflies': 'C_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 4]},
                    {'component': 'Cphi', 'turn': [3, 4]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 4]},
                    {'component': 'c2p', 'turn': [1, 8]},
                    {'component': 'c2p', 'turn': [3, 8]}
                ],
                'monomorphism': {
                    'count': 8,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 4], 'h_index': 1, 'h_symbol': 'C_4'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 4, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 16, 'schoenflies': 'D_8'},
                'period': 4,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 2,
                                'terms': [{'irrep': 'B1', 'multiplicity': 1}, {'irrep': 'B2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 3,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 4, 'family': 'Dn', 'o3_class': 'D4', 'order': 8, 'schoenflies': 'D_4'}
            },
            {
                'centralizer': {'order': 2, 'schoenflies': 'C_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 5]},
                    {'component': 'Cphi', 'turn': [4, 5]},
                    {'component': 'Cphi', 'turn': [2, 5]},
                    {'component': 'Cphi', 'turn': [3, 5]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 10]},
                    {'component': 'c2p', 'turn': [1, 5]},
                    {'component': 'c2p', 'turn': [3, 10]},
                    {'component': 'c2p', 'turn': [2, 5]}
                ],
                'monomorphism': {
                    'count': 10,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 5], 'h_index': 1, 'h_symbol': 'C_5'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 5, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 20, 'schoenflies': 'D_10'},
                'period': 10,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 3,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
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
                                'n': 6,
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
                                'n': 7,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 9,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 10,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 5, 'family': 'Dn', 'o3_class': 'D5', 'order': 10, 'schoenflies': 'D_5'}
            },
            {
                'centralizer': {'order': 2, 'schoenflies': 'C_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 6]},
                    {'component': 'Cphi', 'turn': [5, 6]},
                    {'component': 'Cphi', 'turn': [1, 3]},
                    {'component': 'Cphi', 'turn': [2, 3]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 6]},
                    {'component': 'c2p', 'turn': [1, 3]},
                    {'component': 'c2p', 'turn': [1, 12]},
                    {'component': 'c2p', 'turn': [1, 4]},
                    {'component': 'c2p', 'turn': [5, 12]}
                ],
                'monomorphism': {
                    'count': 12,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 6], 'h_index': 1, 'h_symbol': 'C_6'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 6, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 24, 'schoenflies': 'D_12'},
                'period': 6,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 3,
                                'terms': [{'irrep': 'B1', 'multiplicity': 1}, {'irrep': 'B2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 6, 'family': 'Dn', 'o3_class': 'D6', 'order': 12, 'schoenflies': 'D_6'}
            },
            {
                'centralizer': {'order': 2, 'schoenflies': 'C_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 7]},
                    {'component': 'Cphi', 'turn': [6, 7]},
                    {'component': 'Cphi', 'turn': [2, 7]},
                    {'component': 'Cphi', 'turn': [5, 7]},
                    {'component': 'Cphi', 'turn': [3, 7]},
                    {'component': 'Cphi', 'turn': [4, 7]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 14]},
                    {'component': 'c2p', 'turn': [1, 7]},
                    {'component': 'c2p', 'turn': [3, 14]},
                    {'component': 'c2p', 'turn': [2, 7]},
                    {'component': 'c2p', 'turn': [5, 14]},
                    {'component': 'c2p', 'turn': [3, 7]}
                ],
                'monomorphism': {
                    'count': 14,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 7], 'h_index': 1, 'h_symbol': 'C_7'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 7, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 28, 'schoenflies': 'D_14'},
                'period': 14,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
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
                                'n': 8,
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
                                'n': 9,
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
                                'n': 10,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 11,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 12,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 13,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 14,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 7, 'family': 'Dn', 'o3_class': 'D7', 'order': 14, 'schoenflies': 'D_7'}
            },
            {
                'centralizer': {'order': 2, 'schoenflies': 'C_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 8]},
                    {'component': 'Cphi', 'turn': [7, 8]},
                    {'component': 'Cphi', 'turn': [1, 4]},
                    {'component': 'Cphi', 'turn': [3, 4]},
                    {'component': 'Cphi', 'turn': [3, 8]},
                    {'component': 'Cphi', 'turn': [5, 8]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 8]},
                    {'component': 'c2p', 'turn': [1, 4]},
                    {'component': 'c2p', 'turn': [3, 8]},
                    {'component': 'c2p', 'turn': [1, 16]},
                    {'component': 'c2p', 'turn': [3, 16]},
                    {'component': 'c2p', 'turn': [5, 16]},
                    {'component': 'c2p', 'turn': [7, 16]}
                ],
                'monomorphism': {
                    'count': 16,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 8], 'h_index': 1, 'h_symbol': 'C_8'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 8, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 32, 'schoenflies': 'D_16'},
                'period': 8,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': 'B1', 'multiplicity': 1}, {'irrep': 'B2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 8, 'family': 'Dn', 'o3_class': 'D8', 'order': 16, 'schoenflies': 'D_8'}
            },
            {
                'centralizer': {'order': 2, 'schoenflies': 'C_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 9]},
                    {'component': 'Cphi', 'turn': [8, 9]},
                    {'component': 'Cphi', 'turn': [2, 9]},
                    {'component': 'Cphi', 'turn': [7, 9]},
                    {'component': 'Cphi', 'turn': [1, 3]},
                    {'component': 'Cphi', 'turn': [2, 3]},
                    {'component': 'Cphi', 'turn': [4, 9]},
                    {'component': 'Cphi', 'turn': [5, 9]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 18]},
                    {'component': 'c2p', 'turn': [1, 9]},
                    {'component': 'c2p', 'turn': [1, 6]},
                    {'component': 'c2p', 'turn': [2, 9]},
                    {'component': 'c2p', 'turn': [5, 18]},
                    {'component': 'c2p', 'turn': [1, 3]},
                    {'component': 'c2p', 'turn': [7, 18]},
                    {'component': 'c2p', 'turn': [4, 9]}
                ],
                'monomorphism': {
                    'count': 18,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 9], 'h_index': 1, 'h_symbol': 'C_9'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 9, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 36, 'schoenflies': 'D_18'},
                'period': 18,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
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
                                'n': 4,
                                'terms': [{'irrep': 'E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E4',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': 'E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 9,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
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
                                'n': 10,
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
                                'n': 11,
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
                                'n': 12,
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
                                'n': 13,
                                'terms': [{'irrep': 'E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E4',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 14,
                                'terms': [{'irrep': 'E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 15,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 16,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 17,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 18,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 9, 'family': 'Dn', 'o3_class': 'D9', 'order': 18, 'schoenflies': 'D_9'}
            },
            {
                'centralizer': {'order': 2, 'schoenflies': 'C_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 10]},
                    {'component': 'Cphi', 'turn': [9, 10]},
                    {'component': 'Cphi', 'turn': [1, 5]},
                    {'component': 'Cphi', 'turn': [4, 5]},
                    {'component': 'Cphi', 'turn': [3, 10]},
                    {'component': 'Cphi', 'turn': [7, 10]},
                    {'component': 'Cphi', 'turn': [2, 5]},
                    {'component': 'Cphi', 'turn': [3, 5]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 10]},
                    {'component': 'c2p', 'turn': [1, 5]},
                    {'component': 'c2p', 'turn': [3, 10]},
                    {'component': 'c2p', 'turn': [2, 5]},
                    {'component': 'c2p', 'turn': [1, 20]},
                    {'component': 'c2p', 'turn': [3, 20]},
                    {'component': 'c2p', 'turn': [1, 4]},
                    {'component': 'c2p', 'turn': [7, 20]},
                    {'component': 'c2p', 'turn': [9, 20]}
                ],
                'monomorphism': {
                    'count': 20,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 10], 'h_index': 1, 'h_symbol': 'C_10'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 10, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 40, 'schoenflies': 'D_20'},
                'period': 10,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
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
                                'n': 4,
                                'terms': [{'irrep': 'E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': 'B1', 'multiplicity': 1}, {'irrep': 'B2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E4',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': 'E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 9,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 10,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 10, 'family': 'Dn', 'o3_class': 'D10', 'order': 20, 'schoenflies': 'D_10'}
            },
            {
                'centralizer': {'order': 2, 'schoenflies': 'C_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 11]},
                    {'component': 'Cphi', 'turn': [10, 11]},
                    {'component': 'Cphi', 'turn': [2, 11]},
                    {'component': 'Cphi', 'turn': [9, 11]},
                    {'component': 'Cphi', 'turn': [3, 11]},
                    {'component': 'Cphi', 'turn': [8, 11]},
                    {'component': 'Cphi', 'turn': [4, 11]},
                    {'component': 'Cphi', 'turn': [7, 11]},
                    {'component': 'Cphi', 'turn': [5, 11]},
                    {'component': 'Cphi', 'turn': [6, 11]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 22]},
                    {'component': 'c2p', 'turn': [1, 11]},
                    {'component': 'c2p', 'turn': [3, 22]},
                    {'component': 'c2p', 'turn': [2, 11]},
                    {'component': 'c2p', 'turn': [5, 22]},
                    {'component': 'c2p', 'turn': [3, 11]},
                    {'component': 'c2p', 'turn': [7, 22]},
                    {'component': 'c2p', 'turn': [4, 11]},
                    {'component': 'c2p', 'turn': [9, 22]},
                    {'component': 'c2p', 'turn': [5, 11]}
                ],
                'monomorphism': {
                    'count': 22,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 11], 'h_index': 1, 'h_symbol': 'C_11'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 11, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 44, 'schoenflies': 'D_22'},
                'period': 22,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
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
                                'n': 4,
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
                                'n': 5,
                                'terms': [{'irrep': 'E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E5',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': 'E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E4',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': 'E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 9,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 10,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 11,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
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
                                'n': 12,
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
                                'n': 13,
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
                                'n': 14,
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
                                'n': 15,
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
                                'n': 16,
                                'terms': [{'irrep': 'E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E5',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 17,
                                'terms': [{'irrep': 'E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E4',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 18,
                                'terms': [{'irrep': 'E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 19,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 20,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 21,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 22,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 11, 'family': 'Dn', 'o3_class': 'D11', 'order': 22, 'schoenflies': 'D_11'}
            },
            {
                'centralizer': {'order': 2, 'schoenflies': 'C_2'},
                'class_ids': ['Cphi', 'c2p'],
                'class_size': {'reason': 'continuous-group', 'value': None},
                'elements': [
                    {'component': 'Cphi', 'turn': [0, 1]},
                    {'component': 'Cphi', 'turn': [1, 12]},
                    {'component': 'Cphi', 'turn': [11, 12]},
                    {'component': 'Cphi', 'turn': [1, 6]},
                    {'component': 'Cphi', 'turn': [5, 6]},
                    {'component': 'Cphi', 'turn': [1, 4]},
                    {'component': 'Cphi', 'turn': [3, 4]},
                    {'component': 'Cphi', 'turn': [1, 3]},
                    {'component': 'Cphi', 'turn': [2, 3]},
                    {'component': 'Cphi', 'turn': [5, 12]},
                    {'component': 'Cphi', 'turn': [7, 12]},
                    {'component': 'Cphi', 'turn': [1, 2]},
                    {'component': 'c2p', 'turn': [0, 1]},
                    {'component': 'c2p', 'turn': [1, 12]},
                    {'component': 'c2p', 'turn': [1, 6]},
                    {'component': 'c2p', 'turn': [1, 4]},
                    {'component': 'c2p', 'turn': [1, 3]},
                    {'component': 'c2p', 'turn': [5, 12]},
                    {'component': 'c2p', 'turn': [1, 24]},
                    {'component': 'c2p', 'turn': [1, 8]},
                    {'component': 'c2p', 'turn': [5, 24]},
                    {'component': 'c2p', 'turn': [7, 24]},
                    {'component': 'c2p', 'turn': [3, 8]},
                    {'component': 'c2p', 'turn': [11, 24]}
                ],
                'monomorphism': {
                    'count': 24,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    'setting': [
                        {'g_component': 'Cphi', 'g_turn': [1, 12], 'h_index': 1, 'h_symbol': 'C_12'},
                        {'g_component': 'c2p', 'g_turn': [0, 1], 'h_index': 12, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer': {'order': 48, 'schoenflies': 'D_24'},
                'period': 12,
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
                        'family': 'A1',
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
                        'family': 'A2',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'dim': 2,
                        'family': 'E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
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
                                'n': 3,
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
                                'n': 4,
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
                                'n': 5,
                                'terms': [{'irrep': 'E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'B2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': 'B1', 'multiplicity': 1}, {'irrep': 'B2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E5',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': 'E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E4',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': 'E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E3',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 9,
                                'terms': [{'irrep': 'E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 10,
                                'terms': [{'irrep': 'E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'E1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 11,
                                'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A1',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    },
                                    {
                                        'N': Rational(2,1),
                                        'irrep': 'A2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 12,
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 12, 'family': 'Dn', 'o3_class': 'D12', 'order': 24, 'schoenflies': 'D_12'}
            }
        ],
        'rules': [
            {
                'N': 'every',
                'family': 'Cn',
                'rules': [
                    {
                        'cases': [{'if': 'always', 'terms': ['A']}],
                        'family': 'A1',
                        'tag': {'always': ''},
                        'text': 'A_1 | C_N = A'
                    },
                    {
                        'cases': [{'if': 'always', 'terms': ['A']}],
                        'family': 'A2',
                        'tag': {'always': ''},
                        'text': 'A_2 | C_N = A'
                    },
                    {
                        'cases': [
                            {'if': 'q = 0', 'terms': ['2A']},
                            {'if': 'q = N/2', 'terms': ['2B']},
                            {'if': 'otherwise', 'terms': ['1E_{m}', '2E_{m}']}
                        ],
                        'family': 'E',
                        'm': 'min(q, N - q)',
                        'q': 'n mod N',
                        'tag': {'always': ''},
                        'text': 'E_n | C_N = 2A if q = 0, 2B if q = N/2, 1E_{m} + 2E_{m} otherwise; q = n mod N, m = min(q, N - q)'
                    }
                ]
            },
            {
                'N': 'every',
                'family': 'Dn',
                'rules': [
                    {
                        'cases': [{'if': 'always', 'terms': ['A_1']}],
                        'family': 'A1',
                        'tag': {'always': ''},
                        'text': 'A_1 | D_N = A_1'
                    },
                    {
                        'cases': [{'if': 'always', 'terms': ['A_2']}],
                        'family': 'A2',
                        'tag': {'always': ''},
                        'text': 'A_2 | D_N = A_2'
                    },
                    {
                        'cases': [
                            {'if': 'q = 0', 'terms': ['A_1', 'A_2']},
                            {'if': 'q = N/2', 'terms': ['B_1', 'B_2']},
                            {'if': 'otherwise', 'terms': ['E_{m}']}
                        ],
                        'family': 'E',
                        'm': 'min(q, N - q)',
                        'q': 'n mod N',
                        'tag': {'always': ''},
                        'text': 'E_n | D_N = A_1 + A_2 if q = 0, B_1 + B_2 if q = N/2, E_{m} otherwise; q = n mod N, m = min(q, N - q)'
                    }
                ]
            }
        ]
    },
    'subduction_unitary': {
        'levels': [
            {
                'chain': {
                    'image': 'C_infv',
                    'kind': 'U(2) > O(2)',
                    'rule': 'the matrices of E_n form O(2), acting on the plane as C_infv, for every n; Sym^v = sum over l of r^(v-l) H_l, H_l = E_(ln) (l > 0), A_1 (l = 0)'
                },
                'dim': 2,
                'family': 'E',
                'index': 'n',
                'symmetric': {
                    'bases': {
                        'rule': 'the occupation state |v1, v2> is the state of v = v1 + v2 quanta of harmonic degree l = |v1 - v2| in r^(2 min(v1, v2)) H_l: partner 1 of E_(ln) when v1 > v2, partner 2 when v1 < v2, A_1 when v1 = v2',
                        'v_max': 12
                    },
                    'harmonic': {
                        'l_max_tabulated': 12,
                        'table': [
                            [{'family': 'A1', 'mult': 1}],
                            [{'family': 'E', 'index': 'n', 'mult': 1}],
                            [{'family': 'E', 'index': '2n', 'mult': 1}],
                            [{'family': 'E', 'index': '3n', 'mult': 1}],
                            [{'family': 'E', 'index': '4n', 'mult': 1}],
                            [{'family': 'E', 'index': '5n', 'mult': 1}],
                            [{'family': 'E', 'index': '6n', 'mult': 1}],
                            [{'family': 'E', 'index': '7n', 'mult': 1}],
                            [{'family': 'E', 'index': '8n', 'mult': 1}],
                            [{'family': 'E', 'index': '9n', 'mult': 1}],
                            [{'family': 'E', 'index': '10n', 'mult': 1}],
                            [{'family': 'E', 'index': '11n', 'mult': 1}],
                            [{'family': 'E', 'index': '12n', 'mult': 1}]
                        ]
                    },
                    'rule': 'Sym^v E_n = E_(vn) + E_((v-2)n) + ... + (E_n for odd v, A_1 for even v); the generating function of E_(ln) is t^l/(1-t^2), of A_1 1/(1-t^2)',
                    'table': [
                        [{'family': 'A1', 'mult': 1}],
                        [{'family': 'E', 'index': 'n', 'mult': 1}],
                        [{'family': 'A1', 'mult': 1}, {'family': 'E', 'index': '2n', 'mult': 1}],
                        [
                            {'family': 'E', 'index': '3n', 'mult': 1},
                            {'family': 'E', 'index': 'n', 'mult': 1}
                        ],
                        [
                            {'family': 'A1', 'mult': 1},
                            {'family': 'E', 'index': '4n', 'mult': 1},
                            {'family': 'E', 'index': '2n', 'mult': 1}
                        ],
                        [
                            {'family': 'E', 'index': '5n', 'mult': 1},
                            {'family': 'E', 'index': '3n', 'mult': 1},
                            {'family': 'E', 'index': 'n', 'mult': 1}
                        ],
                        [
                            {'family': 'A1', 'mult': 1},
                            {'family': 'E', 'index': '6n', 'mult': 1},
                            {'family': 'E', 'index': '4n', 'mult': 1},
                            {'family': 'E', 'index': '2n', 'mult': 1}
                        ],
                        [
                            {'family': 'E', 'index': '7n', 'mult': 1},
                            {'family': 'E', 'index': '5n', 'mult': 1},
                            {'family': 'E', 'index': '3n', 'mult': 1},
                            {'family': 'E', 'index': 'n', 'mult': 1}
                        ],
                        [
                            {'family': 'A1', 'mult': 1},
                            {'family': 'E', 'index': '8n', 'mult': 1},
                            {'family': 'E', 'index': '6n', 'mult': 1},
                            {'family': 'E', 'index': '4n', 'mult': 1},
                            {'family': 'E', 'index': '2n', 'mult': 1}
                        ],
                        [
                            {'family': 'E', 'index': '9n', 'mult': 1},
                            {'family': 'E', 'index': '7n', 'mult': 1},
                            {'family': 'E', 'index': '5n', 'mult': 1},
                            {'family': 'E', 'index': '3n', 'mult': 1},
                            {'family': 'E', 'index': 'n', 'mult': 1}
                        ],
                        [
                            {'family': 'A1', 'mult': 1},
                            {'family': 'E', 'index': '10n', 'mult': 1},
                            {'family': 'E', 'index': '8n', 'mult': 1},
                            {'family': 'E', 'index': '6n', 'mult': 1},
                            {'family': 'E', 'index': '4n', 'mult': 1},
                            {'family': 'E', 'index': '2n', 'mult': 1}
                        ],
                        [
                            {'family': 'E', 'index': '11n', 'mult': 1},
                            {'family': 'E', 'index': '9n', 'mult': 1},
                            {'family': 'E', 'index': '7n', 'mult': 1},
                            {'family': 'E', 'index': '5n', 'mult': 1},
                            {'family': 'E', 'index': '3n', 'mult': 1},
                            {'family': 'E', 'index': 'n', 'mult': 1}
                        ],
                        [
                            {'family': 'A1', 'mult': 1},
                            {'family': 'E', 'index': '12n', 'mult': 1},
                            {'family': 'E', 'index': '10n', 'mult': 1},
                            {'family': 'E', 'index': '8n', 'mult': 1},
                            {'family': 'E', 'index': '6n', 'mult': 1},
                            {'family': 'E', 'index': '4n', 'mult': 1},
                            {'family': 'E', 'index': '2n', 'mult': 1}
                        ]
                    ],
                    'v_max_tabulated': 12
                },
                'two_column': [
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'family': 'A1',
                                'kappa': 1,
                                'vectors': [{'components': [{'determinant': [], 'e': Rational(1,1)}], 'mu': 1}]
                            }
                        ],
                        'dim': 1,
                        'n': 0,
                        'partition': [],
                        'table': [{'family': 'A1', 'mult': 1}],
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'family': 'E',
                                'index': 'n',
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
                        'table': [{'family': 'E', 'index': 'n', 'mult': 1}],
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'family': 'E',
                                'index': '2n',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[1, 1], [1, -1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[2, 1], [2, -1]], 'e': Rational(1,1)}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'family': 'A1',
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
                            }
                        ],
                        'dim': 3,
                        'n': 2,
                        'partition': [2],
                        'table': [{'family': 'A1', 'mult': 1}, {'family': 'E', 'index': '2n', 'mult': 1}],
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'family': 'A2',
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
                        'table': [{'family': 'A2', 'mult': 1}],
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'family': 'E',
                                'index': 'n',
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
                        'table': [{'family': 'E', 'index': 'n', 'mult': 1}],
                        'twoS': 1
                    },
                    {
                        'bases': [
                            {
                                'dim': 1,
                                'family': 'A1',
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
                        'table': [{'family': 'A1', 'mult': 1}],
                        'twoS': 0
                    }
                ]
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
                'axial': {'denominator': [2, 2], 'numerator': [1]},
                'polar': {'denominator': [2, 2], 'numerator': [1]}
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
                'axial': {'denominator': [2, 2], 'numerator': [1]},
                'polar': {'denominator': [2, 2], 'numerator': [1]}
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
            'index': '1',
            'level': 'E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1, 0, 1]},
                'polar': {'denominator': [1, 2], 'numerator': [1, 0, 1]}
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
            'index': '2',
            'level': 'E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 1]},
                'polar': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 1]}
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
            'index': '3',
            'level': 'E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 1]}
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
            'index': '4',
            'level': 'E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [1, 2], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                'axial': {'denominator': [2, 2], 'numerator': [2, 3, 3, 1]},
                'polar': {'denominator': [2, 2], 'numerator': [2, 3, 3, 1]}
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
                'axial': {'denominator': [2, 2], 'numerator': [3, 6, 7, 5, 3, 1]},
                'polar': {'denominator': [2, 2], 'numerator': [3, 6, 7, 5, 3, 1]}
            }
        }
    ]
}
